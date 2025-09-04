import numpy as np

def is_power_of_two(n):
    return (n != 0) and (n & (n-1) == 0)

def an_plus(a:np.ndarray, b:np.ndarray, capture_min_max=False, annotate_dims=False):
    if annotate_dims:
        print('SOMA DE MATRIZES')
        print(a.shape)
        print(b.shape)
        print('=')
    r = a + b
    if capture_min_max:
        global_min_max_values(r)
    if annotate_dims:
        print('r')
        print(r.shape)
        print('')

    return r


def an_sigmoid(x:np.ndarray, capture_min_max=False, annotate_dims=False):
    if capture_min_max:
        global_min_max_values(x)
    if annotate_dims:
        print('SIGMOID')
        print(x.shape)
        print('=')
    r = 1 / (1 + np.exp(-x))
    if capture_min_max:
        global_min_max_values(r)
    if annotate_dims:
        print(r.shape)
        print('')
    return r

def softmax(x):
    e_x = np.exp(x - np.max(x))
    r = e_x / e_x.sum(axis=0)
    return r

def an_softmax(x:np.ndarray, capture_min_max=False, annotate_dims=False):
    if annotate_dims:
        print('SOFTMAX')
        print(x.shape)
    r = softmax(x)
    if annotate_dims:
        print('=')
        print(r.shape)
        print('')

    return r

global_max_value = -99999.00
global_min_value = 99999.00


def global_min_max_values(X):
    global global_max_value
    global global_min_value
    if type(X) is np.ndarray:
        for y in X:
            if type(y) is np.ndarray:
                global_min_max_values(y)
            else:
                if float(y) > global_max_value:
                    global_max_value = float(y)
                if float(y) < global_min_value:
                    global_min_value = float(y)
    else:
        if float(X) > global_max_value:
            global_max_value = float(X)
        if float(X) < global_min_value:
            global_min_value = float(X)


def an_dot(a:np.ndarray, b:np.ndarray, capture_min_max=False, annotate_dims=False):
    if capture_min_max:
        global_min_max_values(a)
        global_min_max_values(b)

    if annotate_dims:
        print('MULTIPLICACAO DE MATRIZES')
        print(a.shape)
        print(b.shape)
        print('=')
    r = np.dot(a, b)

    if capture_min_max:
        global_min_max_values(r)

    if annotate_dims:
        print(r.shape)
        print('')

    return r
