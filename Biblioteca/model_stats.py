import importlib
from argparse import ArgumentParser
from mcm.check_results import evaluate_accuracy_bin_quartus, evaluate_accuracy_cat_quartus
import os
from sklearn.calibration import label_binarize
from sklearn.metrics import precision_score, recall_score, accuracy_score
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
import numpy as np

def model_get_quartus_ytrue(model_name):
   f = open(f'{model_name}/ytest.txt')
   ytrue = []
   for i, l in enumerate(f):
      ytrue.append(int(l.strip()))
   f.close()
   f.close()
   return ytrue

def model_get_quartus_yscore_cat(model_name):
   f = open(f'{model_name}/test_bench_results.csv')
   yscore = []
   for i, l in enumerate(f):
      if 'X' in l.upper():
            continue
      yscore.append(int(l.strip()))
   f.close()
   return yscore[:17500]

def model_get_quartus_yscore_bin(model_name):
   f = open(f'{model_name}/test_bench_results.csv')
   config = importlib.import_module(f"{model_name}.config")
   fw = config.FIXED_WIDTH_DEFINITION
   yscore = []
   for i, l in enumerate(f):
         if 'X' in l.upper():
            continue
         val = fw.unconvert(l, 'hex')
         yscore.append(val)
   f.close()
   return yscore[:3695]


def model_get_metrics_bin(model_name,y_score, y_true, limit=0.5):
   if len(y_score) != len(y_true):
      raise ValueError(f'y_score e y_true devem ter o mesmo tamanho {model_name}')
   y_score_2 = (np.array(y_score) >= limit).astype(int)
   return accuracy_score(y_true, y_score_2), precision_score(y_true, y_score_2, average=None), recall_score(y_true, y_score_2, average=None)


def model_get_metrics_cat(model_name, y_score, y_true):
   if len(y_score) != len(y_true):
      raise ValueError(f'y_score e y_true devem ter o mesmo tamanho {model_name}')
   y_score_2 = label_binarize(y_score, classes=[i for i in range(10)])
   y_true_2 = label_binarize(y_true, classes=[i for i in range(10)])
   return accuracy_score(y_true_2, y_score_2), precision_score(y_true_2, y_score_2, average=None), recall_score(y_true_2, y_score_2, average=None)


def model_get_info(folder_name):
   num_layers = None
   bits_length = None
   fixed_length = None
   layer_1 = None
   model_type = None
   layer_2 = None
   layer_3 = None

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
   return model_type, bits_length, fixed_length, num_layers, layer_1, layer_2, layer_3
      
      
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
   
   arqs = ['test_bench_results.csv', 'ytest.txt']
   
   for arq in arqs:
      if not check_file_valid(os.path.join(path, arq)):
         errors.append(f'{arq} invalido')
         valid = False
   return valid, errors


def find_model(path, debug_headers=False):
   m = {'name': path, 'path': os.path.abspath(path), 'valid': None, 'errors': []}
   
   m['type'], m['word_length'], m['fixed_length'], m['hidden_layers'], m['layer_h_1_size'], m['layer_h_2_size'], m['layer_h_3_size'] = model_get_info(m['name'])
   m['valid'], dummy = check_model_valid(m['path'])
   if m['valid'] is True:
      try:
         m['weight_count'] = get_weights_count(os.path.join(m['path'], 'weights.csv'), m['hidden_layers'])
      except StopIteration as e:
         m['weight_count'] = 'Erro'
      if m['type'] == 'bin':
         acc, prec, rec = model_get_metrics_bin(m['name'],model_get_quartus_yscore_bin(m['path']), model_get_quartus_ytrue(m['path']))
      else:
         acc, prec, rec = model_get_metrics_cat(m['name'],model_get_quartus_yscore_cat(m['path']), model_get_quartus_ytrue(m['path']))
         m['acc'] = acc
      for i in range(10):
         if len(prec) <= i:
            m[f'prec_{i}'] = 'N/A'
         else:
            m[f'prec_{i}'] = prec[i]
      for i in range(10):
         if len(rec) <= i:
            m[f'rec_{i}'] = 'N/A'
         else:
            m[f'rec_{i}'] = rec[i]
   else:
      raise ValueError(f'Modelo invalido {m["name"]}')
   return m


if __name__ == '__main__':
   parser = argparse.ArgumentParser()
   parser.add_argument('model_folder', type=str)
   args = parser.parse_args()

   
   model = find_model(args.model_folder)
   del model['path']
   del model['valid']
   del model['errors']
   headers = list(model.keys())
   for h in headers:
      print(h, end=';')
   print('')
   
   dup_checks = {}

   for key, value in model.items():
      if value is None:
         value = ''
      print(value, end=';')
   print('')


def calc_accuracy(y_score: list, y_true: list):
    acertos = 0
    for i in range(len(y_true)):
        if y_score[i] == y_true[i]:
            acertos += 1
    return acertos / len(y_true) 

def calc_recall(y_score: list, y_true: list, class_label: int):
    verdadeiros_positivos = 0
    falsos_negativos = 0
    for i in range(len(y_true)):
        if y_true[i] == class_label:
            if y_score[i] == class_label:
                verdadeiros_positivos += 1
            else:
                falsos_negativos += 1
    return verdadeiros_positivos / (verdadeiros_positivos + falsos_negativos) if (verdadeiros_positivos + falsos_negativos) > 0 else 0

def calc_precision(y_score: list, y_true: list, class_label: int):
    verdadeiros_positivos = 0
    falsos_positivos = 0
    for i in range(len(y_true)):
        if y_true[i] == class_label:
            if y_score[i] == class_label:
                verdadeiros_positivos += 1
        elif y_score[i] == class_label:
            falsos_positivos += 1
    return verdadeiros_positivos / (verdadeiros_positivos + falsos_positivos) if (verdadeiros_positivos + falsos_positivos) > 0 else 0

