import importlib
import os
from argparse import ArgumentParser
from mcm.dataset import mnist_784_fetch_only_zeros_ones, mnist_784_fetch_all
from mcm.xls import xls_convert_to_sim_array



if __name__ == '__main__':
    arg_parser = ArgumentParser()
    arg_parser.add_argument('model_folder', type=str)
    arg_parser.add_argument('--sim_file', type=str, default='sim_xls_input.txt')
    arg_parser.add_argument('--ypred_file', type=str, default='ytest.txt')
    arg_parser.add_argument('--count', type=int, default=-1)
    args = arg_parser.parse_args()

    config = importlib.import_module(f"{args.model_folder}.config")

    if config.MLP_OUTPUT_LAYER == 1:
        X_train, X_test, y_train, y_test = mnist_784_fetch_only_zeros_ones(reduce_values_by=config.REDUCE_X_VALUES_BY)
    else:
        X_train, X_test, y_train, y_test = mnist_784_fetch_all(reduce_values_by=config.REDUCE_X_VALUES_BY)
    print('Training data and target sizes: \n{}, {}'.format(X_train.shape, y_train.shape))
    print('Test data and target sizes: \n{}, {}'.format(X_test.shape, y_test.shape))

    f_sim = open(os.path.join(args.model_folder, args.sim_file), 'w')
    f_ypred = open(os.path.join(args.model_folder, args.ypred_file), 'w')
    fw = config.FIXED_WIDTH_DEFINITION
    count = args.count
    if count == -1:
        count = len(X_test)

    for i in range(count):
        f_sim.write(xls_convert_to_sim_array(fw, X_test[i]))
        f_ypred.write(f'{y_test[i]}\n')
    f_sim.close()
    f_ypred.close()
