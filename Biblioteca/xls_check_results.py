import importlib
from argparse import ArgumentParser
from mcm.check_results import evaluate_accuracy_bin_xls, evaluate_accuracy_cat_xls
import os

if __name__ == '__main__':
    parser = ArgumentParser(description="Check results of simulation against expected values.")
    parser.add_argument('model_folder', type=str)
    parser.add_argument('--ypred', type=str, default='ytest.txt')
    parser.add_argument('--sim', type=str, default='sim_xls_results.txt')
    args = parser.parse_args()
    
    config = importlib.import_module(f"{args.model_folder}.config")
    os.chdir(args.model_folder)

    if config.MLP_OUTPUT_LAYER > 1:
        accuracy = evaluate_accuracy_cat_xls(config.FIXED_WIDTH_DEFINITION, args.ypred, args.sim, verbose=True)
    else:
        accuracy = evaluate_accuracy_bin_xls(config.FIXED_WIDTH_DEFINITION, args.ypred, args.sim, verbose=True)
    print(accuracy)


