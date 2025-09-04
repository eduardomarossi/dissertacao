import argparse
import importlib
import os

import numpy as np
from mcm.genc import (generate_matrice_constant, matmul_c_generator, matsigmoid_c_generator, matadd_c_generator, matsoftmax_cfunc_generator, matsoftmax_c_generator)
from mcm.lut_gen import lut_sigmoid_generate
from mcm.weights import load_weights_hidden_layer

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('model_folder', type=str)
    parser.add_argument('--no-softmax', action='store_true', default=False)
    args = parser.parse_args()
    config = importlib.import_module(f"{args.model_folder}.config")
    filestr = ''
    num_hidden_layers = len(config.MLP_LAYER_SETUP)
    W1, W2, b1, b2, W3, b3, W4, b4 = load_weights_hidden_layer(os.path.join(args.model_folder, "weights.csv"), num_hidden_layers)
    fw = config.FIXED_WIDTH_DEFINITION
    filestr += ("""
#include "xls_int.h"
#include "xls_fixed.h"

typedef unsigned char uint8_t;
typedef XlsFixed<"""+str(fw.width)+""", """+str(fw.q)+""", true> fixed;
""")
    filestr += lut_sigmoid_generate(fw, config.LUT_SIGMOID_MIN_VALUE, config.LUT_SIGMOID_MAX_VALUE, config.LUT_SIGMOID_DROPOFF_BITS) + '\n'
    if config.MLP_OUTPUT_LAYER > 1 and args.no_softmax is False:
        filestr += (matsoftmax_cfunc_generator(config.MLP_OUTPUT_LAYER)) + '\n'
    elif args.no_softmax is True:
        filestr += """ 
typedef struct result_t {
    fixed oi[10];
};
"""

    filestr += ("""
    
#pragma hls_design top
""")
    if config.MLP_OUTPUT_LAYER > 1:
        if args.no_softmax is True:
             filestr += ("""result_t mlp_predict(fixed x[784]) {
        """)
        else:
            filestr += ("""uint8_t mlp_predict(fixed x[784]) {
        """)
    else:
        filestr += ("""fixed mlp_predict(fixed x[784]) {
                """)
    filestr += (generate_matrice_constant('W1', np.array(W1))) + '\n'
    filestr +=(generate_matrice_constant('W2', np.array(W2)))+ '\n'
    if num_hidden_layers > 1:
        filestr +=(generate_matrice_constant('W3', np.array(W3)))+ '\n'
    if num_hidden_layers > 2:
        filestr +=(generate_matrice_constant('W4', np.array(W4)))+ '\n'
    filestr +=(generate_matrice_constant('b1', np.array(b1)))+ '\n'
    filestr +=(generate_matrice_constant('b2', np.array(b2)))+ '\n'
    if num_hidden_layers > 1:
        filestr +=(generate_matrice_constant('b3', np.array(b3)))+ '\n'
    if num_hidden_layers > 2:
        filestr +=(generate_matrice_constant('b4', np.array(b4)))+ '\n'
    filestr +=(matmul_c_generator('x', 'W1', 'mult1', 1, 784, 784, config.MLP_LAYER_SETUP[0]))+ '\n'
    filestr +=(matadd_c_generator('mult1', 'b1', 'hi', 1, config.MLP_LAYER_SETUP[0], 1, config.MLP_LAYER_SETUP[0]))+ '\n'
    filestr +=(matsigmoid_c_generator('hi', 'ho', 1, config.MLP_LAYER_SETUP[0]))+ '\n'
    if num_hidden_layers == 1:
        filestr +=(matmul_c_generator('ho', 'W2', 'mult2', 1, config.MLP_LAYER_SETUP[0], config.MLP_LAYER_SETUP[0], config.MLP_OUTPUT_LAYER))+ '\n'
        if args.no_softmax is True:
            filestr += 'result_t oo;\n\n'
            filestr +=(matadd_c_generator('mult2', 'b2', 'oo.oi', 1, config.MLP_OUTPUT_LAYER, 1, config.MLP_OUTPUT_LAYER, result_var_decl=False))+ '\n'
        else:
            filestr +=(matadd_c_generator('mult2', 'b2', 'oi', 1, config.MLP_OUTPUT_LAYER, 1, config.MLP_OUTPUT_LAYER))+ '\n'
        
    elif num_hidden_layers == 2:
        filestr +=(matmul_c_generator('ho', 'W2', 'mult2', 1, config.MLP_LAYER_SETUP[0], config.MLP_LAYER_SETUP[0], config.MLP_LAYER_SETUP[1]))+ '\n'
        filestr +=(matadd_c_generator('mult2', 'b2', 'hi2', 1, config.MLP_LAYER_SETUP[1], 1, config.MLP_LAYER_SETUP[1]))+ '\n'
        filestr +=(matsigmoid_c_generator('hi2', 'ho2', 1, config.MLP_LAYER_SETUP[1]))+ '\n'
        filestr +=(matmul_c_generator('ho2', 'W3', 'mult3', 1, config.MLP_LAYER_SETUP[1], config.MLP_LAYER_SETUP[1], config.MLP_OUTPUT_LAYER))+ '\n'

        if args.no_softmax is True:
            filestr += 'result_t oo;\n\n'
            filestr +=(matadd_c_generator('mult3', 'b3', 'oo.oi', 1, config.MLP_OUTPUT_LAYER, 1, config.MLP_OUTPUT_LAYER, result_var_decl=False))+ '\n'
        else:
            filestr +=(matadd_c_generator('mult3', 'b3', 'oi', 1, config.MLP_OUTPUT_LAYER, 1, config.MLP_OUTPUT_LAYER))+ '\n'
        
    elif num_hidden_layers == 3:
        filestr +=(matmul_c_generator('ho', 'W2', 'mult2', 1, config.MLP_LAYER_SETUP[0], config.MLP_LAYER_SETUP[0], config.MLP_LAYER_SETUP[1]))+ '\n'
        filestr +=(matadd_c_generator('mult2', 'b2', 'hi2', 1, config.MLP_LAYER_SETUP[1], 1, config.MLP_LAYER_SETUP[1]))+ '\n'
        filestr +=(matsigmoid_c_generator('hi2', 'ho2', 1, config.MLP_LAYER_SETUP[1]))+ '\n'
        filestr +=(matmul_c_generator('ho2', 'W3', 'mult3', 1, config.MLP_LAYER_SETUP[1], config.MLP_LAYER_SETUP[1], config.MLP_LAYER_SETUP[2]))+ '\n'
        filestr +=(matadd_c_generator('mult3', 'b3', 'hi3', 1, config.MLP_LAYER_SETUP[2], 1, config.MLP_LAYER_SETUP[2]))+ '\n'
        filestr +=(matsigmoid_c_generator('hi3', 'ho3', 1, config.MLP_LAYER_SETUP[2]))+ '\n'
        filestr +=(matmul_c_generator('ho3', 'W4','mult4', 1, config.MLP_LAYER_SETUP[2], config.MLP_LAYER_SETUP[2], config.MLP_OUTPUT_LAYER))+ '\n'
        if args.no_softmax is True:
            filestr += 'result_t oo;\n\n'
            filestr +=(matadd_c_generator('mult4', 'b4', 'oo.oi', 1, config.MLP_OUTPUT_LAYER, 1, config.MLP_OUTPUT_LAYER, result_var_decl=False))+ '\n'
        else:
            filestr +=(matadd_c_generator('mult4', 'b4', 'oi', 1, config.MLP_OUTPUT_LAYER, 1, config.MLP_OUTPUT_LAYER))+ '\n'
 

    if config.MLP_OUTPUT_LAYER == 1:
        filestr +=(matsigmoid_c_generator('oi', 'oo', 1, 1))+ '\n'
    elif args.no_softmax is False:
        filestr +=(matsoftmax_c_generator('oi', 'oo'))+ '\n'

    filestr +=("return oo;\n}\n")
    f = open(os.path.join(args.model_folder, "main.cc"), 'w')
    f.write(filestr)
    f.close()
    #print(matprint('oo', 1, 1))
