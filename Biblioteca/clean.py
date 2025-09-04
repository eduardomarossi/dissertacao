import os
import shutil
import sys
import argparse 

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('model_folder', type=str)
    args = parser.parse_args()

    os.chdir(os.path.join(os.getcwd(), args.model_folder))
    try:
        shutil.rmtree("quartus1")
    except:
        pass
    try:
        shutil.rmtree("__pycache__")
    except:
        pass
    try:
        os.unlink("sim_xls_input.txt")
    except:
        pass
    try:
        os.unlink("sim_xls_results.txt")
    except:
        pass
    try:
        os.unlink("test_bench_results.csv")
    except:
        pass
    try:
        os.unlink("ytest.txt")
    except:
        pass
    try:
        os.unlink("weights.csv")
    except:
        pass
    try:
        os.unlink("stats.csv")
    except:
        pass
    try:
        os.unlink("main.cc")
    except:
        pass
    try:
        os.unlink("mlp_predict.v")
    except:
        pass
    try:
        os.unlink("main.ir")
    except:
        pass
    try:
        os.unlink("main.ir_optimized")
    except:
        pass