import importlib
from argparse import ArgumentParser
from mcm.check_results import evaluate_accuracy_bin_quartus, evaluate_accuracy_cat_quartus
import os

if __name__ == '__main__':
    parser = ArgumentParser(description="Check results of simulation against expected values.")
    parser.add_argument('model_folder', type=str)
    parser.add_argument('--ypred', type=str, default='ytest.txt')
    parser.add_argument('--testbench_results', type=str, default='test_bench_results.csv')
    args = parser.parse_args()
    config = importlib.import_module(f"{args.model_folder}.config")
    os.chdir(args.model_folder)
    if config.MLP_OUTPUT_LAYER > 1:
        accuracy = evaluate_accuracy_cat_quartus(config.FIXED_WIDTH_DEFINITION, args.ypred, args.testbench_results, verbose=True)
    else:
        accuracy = evaluate_accuracy_bin_quartus(config.FIXED_WIDTH_DEFINITION, args.ypred, args.testbench_results, verbose=True)
    print(accuracy)


