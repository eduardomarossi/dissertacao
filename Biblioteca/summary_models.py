from doctest import debug
import os
import re
from datetime import timedelta
import argparse
import importlib
from mcm.check_results import evaluate_accuracy_bin_quartus, evaluate_accuracy_cat_quartus
from mcm.weights import get_weights_count
from pathlib import Path
import hashlib

import pip

def shasum_file(file_path):
   BUF_SIZE = 65536  
   sha1 = hashlib.sha1()
   with open(file_path, 'rb') as f:
    while True:
        data = f.read(BUF_SIZE)
        if not data:
            break
        sha1.update(data)
   return sha1.hexdigest()
   

def model_get_original_accuracy(model_name):
   if not os.path.exists(os.path.join(model_name, 'stats.csv')):
      return None
   f = open(os.path.join(model_name, 'stats.csv'), 'r')
   lines = f.readlines()
   f.close()
   return lines[1].strip()

def model_get_quartus_accuracy(model_name):
   if '3p' in model_name:
      model_name = model_name.replace('3p', '1p')
   if '5p' in model_name:
      model_name = model_name.replace('5p', '1p')
   if not os.path.exists(os.path.join(model_name, 'test_bench_results.csv')):
      return None
   config = importlib.import_module(f"{model_name}.config")
   original_path = os.getcwd()
   os.chdir(model_name)
   if config.MLP_OUTPUT_LAYER > 1:
        accuracy = evaluate_accuracy_cat_quartus(config.FIXED_WIDTH_DEFINITION, 'ytest.txt', 'test_bench_results.csv', verbose=False)
   else:
        accuracy = evaluate_accuracy_bin_quartus(config.FIXED_WIDTH_DEFINITION, 'ytest.txt', 'test_bench_results.csv',verbose=False)
   os.chdir(original_path)
   return accuracy

def model_get_fmax(model_path):
   if not os.path.exists(os.path.join(model_path, 'quartus1', 'fmax.txt')):
      return 'Error'
   fp = open(os.path.join(model_path, 'quartus1', 'fmax.txt'), 'r')
   for line in fp:
      if 'Fmax = ' in line.strip():
         m1 = re.search('Fmax = ([0-9.]+)', line.strip())
         if m1:
            return m1.group(1)
   fp.close()
   return 'Error'

def model_get_lut_count(model_path):
   if not os.path.exists(os.path.join(model_path, 'main.cc')):
      return 'Error'
   fp = open(os.path.join(model_path, 'main.cc'), 'r')
   for line in fp:
      if '#define LUT_SIZE' in line.strip():
         parts = line.split()
         if len(parts) == 3:
            return parts[2]
   fp.close()
   return 'Error'

def model_get_info(folder_name):
   device = 'Cyclone IV'
   num_layers = None
   bits_length = None
   fixes_length = None
   layer_1 = None
   model_type = None
   layer_2 = None
   layer_3 = None
   pipeline_stages = 1
   delay_model = 'unit'
   
   if folder_name.endswith('_ag7') or folder_name.endswith('_ag7_fast') :
      device = 'Agrilex 7'
   elif folder_name.endswith('_ar10') or folder_name.endswith('_ar10_fast'):
      device = 'Arria 10'
   elif folder_name.endswith('_ar2') or folder_name.endswith('_ar2_fast'):
      device = 'Arria 2'
   elif folder_name.endswith('_max10'):
      device = 'MAX10'

   m1 = re.search('_(unit|asap7|sky130)', folder_name)
   if m1:
      delay_model = m1.group(1)
   
   m1 = re.search('_([0-9])p', folder_name)
   if m1:
      pipeline_stages = m1.group(1)

   p1 = '([a-z]{3})_([0-9]+)w_([0-9]+)q_1l_([0-9]+)n'
   m1 = re.search(p1, folder_name)
   if m1:
      model_type = m1.group(1)
      bits_length = m1.group(2)
      fixed_length = m1.group(3)
      num_layers = 1
      layer_1 = m1.group(4)
   
   p1 = '([a-z]{3})_([0-9]+)w_([0-9]+)q_2l_([0-9]+)n_([0-9]+)n'
   m1 = re.search(p1, folder_name)
   if m1:
      model_type = m1.group(1)
      bits_length = m1.group(2)
      fixed_length = m1.group(3)
      num_layers = 2
      layer_1 = m1.group(4)
      layer_2 = m1.group(5)
      
   p1 = '([a-z]{3})_([0-9]+)w_([0-9]+)q_3l_([0-9]+)n_([0-9]+)n_([0-9]+)n'
   m1 = re.search(p1, folder_name)
   if m1:
      model_type = m1.group(1)
      bits_length = m1.group(2)
      fixed_length = m1.group(3)
      num_layers = 3
      layer_1 = m1.group(4)
      layer_2 = m1.group(5)
      layer_3 = m1.group(6)
   return model_type, bits_length, fixed_length, num_layers, layer_1, layer_2, layer_3, device, pipeline_stages, delay_model
      
      
def check_file_valid(path):
   try:
      file_size = os.path.getsize(path)
      if file_size == 0:
         return False
      else:
         return True
   except FileNotFoundError as e:
      return False
   
     
def check_model_valid(path):
   errors = []
   valid = True
   
   arqs = ['test_bench_results.csv', 'ytest.txt', 'quartus1/simulate.log', 'stats.csv']
   
   for arq in arqs:
      if not check_file_valid(os.path.join(path, arq)):
         errors.append(f'{arq} invalido')
         valid = False
   return valid, errors
 
def model_get_compile_data(model_path):
   fits = 'N/A'
   peak_mem = 'N/A'
   logic_units = 'N/A'
   time_elapsed = 'N/A'
   
   if not os.path.exists(os.path.join(model_path, 'quartus1', 'compile.log')):
      return fits, peak_mem, logic_units, time_elapsed

   peak_mem = 0
   time_elapsed = timedelta()
   logic_units = 0
   fp = open(os.path.join(model_path, 'quartus1', 'compile.log'), 'r')
   for i, l in enumerate(fp):
      m1 = re.search('Implemented ([0-9]+) logic cells', l)
      if m1 is not None:
         logic_units = m1.group(1)
      
      m1 = re.search('Elapsed time: ([0-9]+):([0-9]+):([0-9]+)', l)
      if m1 is not None:
         time_elapsed += timedelta(hours=int(m1.group(1)), minutes=int(m1.group(2)), seconds=int(m1.group(3)))
      
      m1 = re.search('Peak virtual memory: ([0-9]+) megabytes', l)
      if m1 is not None:
         if int(m1.group(1)) > peak_mem:
            peak_mem = int(m1.group(1))
      
      if "Can't fit design in device" in l:
         fits = 'Nao'

      if 'Full Compilation was successful' in l:
         fits = 'Sim'
   
   return fits, peak_mem, logic_units, time_elapsed
   

def find_models_r(path):
   r = {}
   for p in Path(path).rglob('config.py'):
      name = os.path.basename(os.path.dirname(p))
      r[name] = {'name': name, 'path': os.path.dirname(p), 'valid': None, 'errors': []}
      
   return r

def find_models(path, debug_headers=False):
   r = find_models_r(path)
   
   for m in r.values():
      if debug_headers:
         m['valid'], m['errors'] = check_model_valid(m['path'])
      else: 
         m['valid'], dummy = check_model_valid(m['path'])
      m['type'], m['word_length'], m['fixed_length'], m['hidden_layers'], m['layer_h_1_size'], m['layer_h_2_size'], m['layer_h_3_size'], m['device'], m['pipeline_stages'], m['delay_model'] = model_get_info(m['name'])
      if debug_headers:
         if os.path.exists(os.path.join(m['path'], 'main.cc')):
            m['main_cc_sha1'] = shasum_file(os.path.join(m['path'], 'main.cc'))
         else:
            m['main_cc_sha1'] = 'Nao encontrado'
         if os.path.exists(os.path.join(m['path'], 'quartus1', 'compile.log')):
            m['quartus_compile_sha1'] = shasum_file(os.path.join(m['path'], 'quartus1', 'compile.log'))
         else:
            m['quartus_compile_sha1'] = 'Nao encontrado'
         if os.path.exists(os.path.join(m['path'], 'test_bench_results.csv')):
            m['quartus_testbench_sha1'] = shasum_file(os.path.join(m['path'], 'test_bench_results.csv'))
         else:
            m['quartus_testbench_sha1'] = 'Nao encontrado'
            if os.path.exists(os.path.join(m['path'], 'quartus1', 'test_bench_results.csv')):
               m['quartus_testbench_sha1'] = shasum_file(os.path.join(m['path'], 'quartus1', 'test_bench_results.csv'))
      
      if m['valid'] is True:
         m['original_accuracy'] = model_get_original_accuracy(m['name'])
         m['final_accuracy'] = model_get_quartus_accuracy(m['name'])
         try:
            m['weight_count'] = get_weights_count(os.path.join(m['path'], 'weights.csv'), m['hidden_layers'])
         except StopIteration as e:
            m['weight_count'] = 'Erro'
         m['lut_size'] = model_get_lut_count(m['path'])
         m['fits'], m['peak_mem'], m['logic_units'], m['time_elapsed'] = model_get_compile_data(m['path'])
         if m['fits'] == 'Sim':
            m['fmax'] = model_get_fmax(m['path'])
         else:
            m['fmax'] = ''
      if not debug_headers:       
         del m['path']
         del m['errors']
   return r

if __name__ == '__main__':
   parser = argparse.ArgumentParser()
   parser.add_argument('--invalid-only', action='store_true', default=False)
   parser.add_argument('--valid-only', action='store_true', default=False)
   parser.add_argument('--debug-headers', action='store_true', default=False)
   args = parser.parse_args()
   
   models = find_models('.', args.debug_headers)
   headers = list(list(models.values())[0].keys())
   for h in headers:
      print(h, end=';')
   print('')
   
   dup_checks = {}

   for model in models.values():
      if model['name'] in dup_checks:
         continue
      dup_checks[model['name']] = True
      if args.invalid_only and model['valid']:
         continue
      if args.valid_only and not model['valid']:
         continue
      for key, value in model.items():
         if value is None:
            value = ''
         print(value, end=';')
      print('')