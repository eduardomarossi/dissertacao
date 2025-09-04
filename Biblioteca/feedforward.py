import importlib
import os
from mcm.check_results import evaluate_accuracy_cat, evaluate_accuracy_bin
from mcm.dataset import mnist_784_fetch_all, mnist_784_fetch_only_zeros_ones
from mcm.feedforward import forwardpropagation_cat_one_hidden_layer, forwardpropagation_bin_one_hidden_layer, forwardpropagation_bin_two_hidden_layer, forwardpropagation_bin_three_hidden_layer, forwardpropagation_cat_two_hidden_layer, forwardpropagation_cat_three_hidden_layer
from mcm.math_utils import global_max_value, global_min_value
from mcm.weights import load_weights_hidden_layer
import argparse

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('model_folder', type=str)
    parser.add_argument('--annotate_dims', action='store_true', help='Annotate dimensions during forward propagation')
    args = parser.parse_args()
    config = importlib.import_module(f"{args.model_folder}.config")
    num_hidden_layers = len(config.MLP_LAYER_SETUP)
    print(num_hidden_layers)
    W1, W2, b1, b2, W3, b3, W4, b4 = load_weights_hidden_layer(os.path.join(args.model_folder, 'weights.csv'), num_hidden_layers)

    print('W1 = ', W1.shape)
    print('W2 = ', W2.shape)
    print('b1 = ', b1.shape)
    print('b2 = ', b2.shape)

    if num_hidden_layers > 1:
        print('W3 = ', W3.shape)
        print('b3 = ', b3.shape)
    if num_hidden_layers > 2:
        print('W4 = ', W4.shape)
        print('b4 = ', b4.shape)
    
    if config.MLP_OUTPUT_LAYER > 1:
        X_train, X_test, y_train, y_test = mnist_784_fetch_all(reduce_values_by=config.REDUCE_X_VALUES_BY)
        if num_hidden_layers == 1:
            y_pred = forwardpropagation_cat_one_hidden_layer(X_test, W1, b1, W2, b2, annotate_dims=args.annotate_dims)
        elif num_hidden_layers == 2:
            y_pred = forwardpropagation_cat_two_hidden_layer(X_test, W1, b1, W2, b2, W3, b3, annotate_dims=args.annotate_dims)
        elif num_hidden_layers == 3:
            y_pred = forwardpropagation_cat_three_hidden_layer(X_test, W1, b1, W2, b2, W3, b3, W4, b4, annotate_dims=args.annotate_dims)
        else:
            raise ValueError("Unsupported number of hidden layers")
        print('Acurácia: ', evaluate_accuracy_cat(y_test.reshape(-1), y_pred, verbose=True))
    else:
        X_train, X_test, y_train, y_test = mnist_784_fetch_only_zeros_ones(reduce_values_by=config.REDUCE_X_VALUES_BY)
        if num_hidden_layers == 1:
            y_pred = forwardpropagation_bin_one_hidden_layer(X_test, W1, b1, W2, b2, annotate_dims=args.annotate_dims)
        elif num_hidden_layers == 2:
            y_pred = forwardpropagation_bin_two_hidden_layer(X_test, W1, b1, W2, b2, W3, b3, annotate_dims=args.annotate_dims)
        elif num_hidden_layers == 3:
            y_pred = forwardpropagation_bin_three_hidden_layer(X_test, W1, b1, W2, b2, W3, b3, W4, b4, annotate_dims=args.annotate_dims)
        else:
            raise ValueError("Unsupported number of hidden layers")
        print('Acurácia: ', evaluate_accuracy_bin(y_test.reshape(-1), y_pred.reshape(-1), verbose=True))
    print('global max value = ', global_max_value)
    print('global min value = ', global_min_value)
