from sklearn.datasets import fetch_openml
import numpy as np
from sklearn.model_selection import train_test_split
from mcm.math_utils import is_power_of_two


def mnist_784_fetch_all(shuffle=False, test_size=0.25, reduce_values_by=4):
    #print('Filter only 1s and 0s')
    X_all, Y_all = fetch_openml("mnist_784", version=1, return_X_y=True, as_frame=False, cache=True)

    if reduce_values_by > 1:
        if not is_power_of_two(reduce_values_by):
            raise ValueError("reduce_values_by must be a power of two")
        for i in range(len(X_all)):
            for p in range(len(X_all[i])):
                X_all[i][p] = int(X_all[i][p] / reduce_values_by)

    #print('X_01 shape: {}, Y_01 shape: {}'.format(X_01.shape, Y_01.shape))
    X_train, X_test, y_train, y_test = train_test_split(X_all, Y_all, shuffle=shuffle, test_size=test_size)
    #print('Training data and target sizes: \n{}, {}'.format(X_train.shape, y_train.shape))
    #print('Test data and target sizes: \n{}, {}'.format(X_test.shape, y_test.shape))
    return X_train, X_test, y_train, y_test

def mnist_784_fetch_only_zeros_ones(shuffle=False, test_size=0.25, reduce_values_by=4):
    X, y = fetch_openml("mnist_784", version=1, return_X_y=True, as_frame=False, cache=True)

    # iniciando somente com 0 e 1
    zeros = 0
    uns = 0
    for i in y:
        if int(i) == 0:
            zeros += 1
        elif int(i) == 1:
            uns += 1

    X_all = np.zeros((zeros + uns, 784))
    y_all = np.zeros(zeros + uns)
    for i in range(len(y)):
        j = 0

        if int(y[i]) == 0 or int(y[i]) == 1:
            X_all[j] = X[i]
            y_all[j] = y[i]
            j += 1

    #print('Filter only 1s and 0s')
    X_all, Y_all = fetch_openml("mnist_784", version=1, return_X_y=True, as_frame=False, cache=True)


    if reduce_values_by > 1:
        if not is_power_of_two(reduce_values_by):
            raise ValueError("reduce_values_by must be a power of two")
        for i in range(len(X_all)):
            for p in range(len(X_all[i])):
                X_all[i][p] = int(X_all[i][p] / reduce_values_by)

    #print('X_all shape: {}, Y_all shape: {}'.format(X_all.shape, Y_all.shape))
    X_01 = []
    Y_01 = []
    for i in range(len(Y_all)):
        if int(Y_all[i]) == 0 or int(Y_all[i]) == 1:
            X_01.append(X_all[i])
            Y_01.append(Y_all[i])

    X_01 = np.array(X_01)
    Y_01 = np.array(Y_01)


    #print('X_01 shape: {}, Y_01 shape: {}'.format(X_01.shape, Y_01.shape))
    X_train, X_test, y_train, y_test = train_test_split(X_01, Y_01, shuffle=shuffle, test_size=test_size)
    #print('Training data and target sizes: \n{}, {}'.format(X_train.shape, y_train.shape))
    #print('Test data and target sizes: \n{}, {}'.format(X_test.shape, y_test.shape))
    return X_train, X_test, y_train, y_test