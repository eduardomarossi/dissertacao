import numpy as np

from mcm.fixed import FixedWidthPrecision
from mcm.utils import sim_get_first_value


def evaluate_accuracy_bin(y_test: np.ndarray, y_pred: np.ndarray, verbose=False):
    if y_pred.shape != y_test.shape:
        print(y_pred.shape, y_test.shape)
        raise ValueError('y_pred and y_test must have same shape')

    acertos = 0
    for i in range(y_pred.shape[0]):
        predicted = 1 if y_pred[i] > 0.5 else 0
        test = int(y_test[i])
        if predicted == test:
            acertos += 1
            continue
        if verbose:
            print("Error at index", i, " Expected: ", test, "Actual: ", predicted)

    return acertos / y_pred.shape[0]


def evaluate_accuracy_cat(y_test: np.ndarray, y_pred: np.ndarray, verbose=False):
    acertos = 0
    for i in range(y_pred.shape[0]):
        predicted = np.argmax(y_pred[i])
        test = int(y_test[i])
        if predicted == test:
            acertos += 1
            continue
        if verbose:
            print("Error at index", i, " Expected: ", test, "Actual: ", predicted)

    return acertos / y_pred.shape[0]

def evaluate_accuracy_bin_xls(fw: FixedWidthPrecision, ypred: str, sim: str, verbose=False):
    f = open(ypred)
    results = []
    for line in f.readlines():
        val = float(line.strip())
        if val > 0.5:
            results.append(1)
        else:
            results.append(0)
    f.close()

    f = open(sim)
    results_sim = []
    for line in f.readlines():
        mystr = sim_get_first_value(line)
        val = fw.unconvert(mystr, 'hex')
        
        if val > 0.5:
            results_sim.append(1)
        else:
            results_sim.append(0)
    f.close()
    acertos = 0

    for i in range(len(results)):
        if results[i] == results_sim[i]:
            acertos += 1
            continue
        if verbose:
            print("Error at index", i)
            print("Expected:", results[i])
            print("Got:", results_sim[i])

    return acertos / len(results)



def evaluate_accuracy_cat_xls(fw: FixedWidthPrecision, ypred: str, sim: str, verbose=False):
    f = open(ypred)
    results = []
    for line in f.readlines():
        val = int(line.strip())
        results.append(val)
    f.close()

    f = open(sim)
    results_sim = []
    for line in f.readlines():
        mystr = sim_get_first_value(line)
        val = int(mystr, 16)
        results_sim.append(int(val))
    f.close()
    acertos = 0

    for i in range(len(results)):
        if results[i] == results_sim[i]:
            acertos += 1
            continue
        if verbose:
            print("Error at index", i)
            print("Expected:", results[i])
            print("Got:", results_sim[i])

    return acertos / len(results)


def evaluate_accuracy_bin_quartus(fw: FixedWidthPrecision, ypred: str, testbench_results: str, verbose=False):
    f = open(ypred)
    results = []
    for line in f.readlines():
        val = float(line.strip())
        if val > 0.5:
            results.append(1)
        else:
            results.append(0)
    f.close()

    f = open(testbench_results)
    results_sim = []
    vals = []
    for line in f.readlines():
        if 'X' in line.upper():
            continue
        val = fw.unconvert(line, 'hex')
        vals.append(val)
    max_val = np.max(vals)
    normalized = np.array(vals) / max_val
    #normalized = vals
    for k in normalized:
        if k > 0.5:
            results_sim.append(1)
        else:
            results_sim.append(0)
    f.close()
    acertos = 0

    for i in range(len(results)):
        if results[i] == results_sim[i]:
            acertos += 1
            continue
        if verbose:
            print("Error at index", i)
            print("Expected:", results[i])
            print("Got:", results_sim[i])

    return acertos / len(results)



def quartus_ytest_ysim_cat(fw: FixedWidthPrecision, ypred: str, testbench_results: str):
    f = open(ypred)
    results = []
    for line in f.readlines():
        val = int(line.strip())
        results.append(val)
    f.close()

    f = open(testbench_results)
    results_sim = []
    for line in f.readlines():
        if 'X' in line.upper():
            continue
        val = int(line.strip())
        results_sim.append(val)
    f.close()

    if len(results) != len(results_sim):
        raise ValueError("Length of results and results_sim do not match")

    return results, results_sim


def evaluate_accuracy_cat_quartus(fw: FixedWidthPrecision, ypred: str, testbench_results: str, verbose=False):
    f = open(ypred)
    results = []
    for line in f.readlines():
        val = int(line.strip())
        results.append(val)
    f.close()

    f = open(testbench_results)
    results_sim = []
    for line in f.readlines():
        if 'X' in line.upper():
            continue
        val = int(line.strip())
        results_sim.append(val)
    f.close()
    acertos = 0

    for i in range(len(results)):
        if results[i] == results_sim[i]:
            acertos += 1
            continue
        if verbose:
            print("Error at index", i)
            print("Expected:", results[i])
            print("Got:", results_sim[i])

    return acertos / len(results)



def evaluate_accuracy_cat_quartus_alt(fw: FixedWidthPrecision, ypred: str, testbench_results: str, verbose=False):
    f = open(ypred)
    results = []
    for line in f.readlines():
        val = int(line.strip())
        results.append(val)
    f.close()

    f = open(testbench_results)
    results_sim = []
    for line in f.readlines():
        r_line = []
        if 'X' in line.upper():
            continue
        word_size = fw.width // 4
        for j in range(0, len(line)-1, word_size):
            #print(line[j:j + word_size])
            word = fw.unconvert(line[j:j + word_size], 'hex')
            r_line.append(word)
        results_sim.append(list(reversed(r_line)))
    f.close()
    acertos = 0

    print(results_sim)
    for i in range(len(results)):
        if results[i] == np.argmax(results_sim[i]):
            acertos += 1
            continue
        if verbose:
            print("Error at index", i)
            print("Expected:", results[i])
            print("Got: ", results_sim[i] , " ", np.argmax(results_sim[i]))

    return acertos / len(results)


def quartus_ytest_ysim_cat_alt(fw: FixedWidthPrecision, ypred: str, testbench_results: str):
    f = open(ypred)
    results = []
    for line in f.readlines():
        val = int(line.strip())
        results.append(val)
    f.close()

    f = open(testbench_results)
    results_sim = []
    for line in f.readlines():
        r_line = []
        if 'X' in line.upper():
            continue
        word_size = fw.width // 4
        for j in range(0, len(line)-1, word_size):
            #print(line[j:j + word_size])
            word = fw.unconvert(line[j:j + word_size], 'hex')
            r_line.append(word)
        results_sim.append(list(reversed(r_line)))
    f.close()

    return results, results_sim