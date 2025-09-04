from ipaddress import _BaseV4
import numpy as np
from mcm.math_utils import global_min_max_values, an_dot, an_plus, an_sigmoid, an_softmax


def forwardpropagation_bin_one_hidden_layer(X:np.ndarray, W1:np.ndarray, b1:np.ndarray, W2:np.ndarray, b2:np.ndarray, capture_min_max=False, annotate_dims=False):
    if annotate_dims:
        print('FORWARD PROPAGATION')
        print('hi = X*W1 + b1')

    if capture_min_max:
        global_min_max_values(X)
        global_min_max_values(W1)
        global_min_max_values(b1)
        global_min_max_values(W2)
        global_min_max_values(b2)

    mult1 = an_dot(X, W1, capture_min_max=capture_min_max, annotate_dims=annotate_dims)
    if capture_min_max:
        global_min_max_values(mult1)
    hidden_layer_input = an_plus(mult1, b1, capture_min_max=capture_min_max, annotate_dims=annotate_dims)

    if capture_min_max:
        global_min_max_values(hidden_layer_input)
    if annotate_dims:
        print('ho = sigmoid(hi)')
        print('oi = ho*W2 + b2')

    hidden_layer_output = an_sigmoid(hidden_layer_input, capture_min_max=capture_min_max, annotate_dims=annotate_dims)
    mult2 = an_dot(hidden_layer_output, W2, capture_min_max=capture_min_max, annotate_dims=annotate_dims)
    if capture_min_max:
        global_min_max_values(mult2)
        global_min_max_values(hidden_layer_output)


    output_layer_input = an_plus(mult2, b2, capture_min_max=capture_min_max, annotate_dims=annotate_dims)
    if capture_min_max:
        global_min_max_values(output_layer_input)

    if annotate_dims:
        print('oo = sigmoid(oi)')
    output_layer_output = an_sigmoid(output_layer_input, capture_min_max=capture_min_max, annotate_dims=annotate_dims)

    if capture_min_max:
        global_min_max_values(output_layer_output)

    return output_layer_output



def forwardpropagation_bin_two_hidden_layer(X:np.ndarray, W1:np.ndarray, b1:np.ndarray, W2:np.ndarray, b2:np.ndarray, W3:np.ndarray, b3:np.ndarray, annotate_dims=False):
    if annotate_dims:
        print('FORWARD PROPAGATION')
        print('hi = X*W1 + b1')

    mult1 = an_dot(X, W1, annotate_dims=annotate_dims)

    hidden_layer_input = an_plus(mult1, b1, annotate_dims=annotate_dims)

    if annotate_dims:
        print('ho = sigmoid(hi)')
        print('hi2 = ho*W2 + b2')

    hidden_layer_output = an_sigmoid(hidden_layer_input, annotate_dims=annotate_dims)
    mult2 = an_dot(hidden_layer_output, W2,  annotate_dims=annotate_dims)
    hidden_layer_input_2 = an_plus(mult2, b2,  annotate_dims=annotate_dims)

    if annotate_dims:
        print('ho2 = sigmoid(hi2)')
        print('oi = ho*W3 + b3')

    hidden_layer_output_2 = an_sigmoid(hidden_layer_input_2, annotate_dims=annotate_dims)

    mult3 = an_dot(hidden_layer_output_2, W3,  annotate_dims=annotate_dims)
    output_layer_input = an_plus(mult3, b3,  annotate_dims=annotate_dims)

    if annotate_dims:
        print('oo = sigmoid(ho2)')
    output_layer_output = an_sigmoid(output_layer_input, annotate_dims=annotate_dims)
 

    return output_layer_output



def forwardpropagation_bin_three_hidden_layer(X:np.ndarray, W1:np.ndarray, b1:np.ndarray, W2:np.ndarray, b2:np.ndarray,  W3:np.ndarray, b3:np.ndarray,  W4:np.ndarray, b4:np.ndarray,annotate_dims=False):
    if annotate_dims:
        print('FORWARD PROPAGATION')
        print('hi = X*W1 + b1')

    mult1 = an_dot(X, W1, annotate_dims=annotate_dims)

    hidden_layer_input = an_plus(mult1, b1, annotate_dims=annotate_dims)

    if annotate_dims:
        print('ho = sigmoid(hi)')
        print('hi2 = ho*W2 + b2')

    hidden_layer_output = an_sigmoid(hidden_layer_input, annotate_dims=annotate_dims)
    mult2 = an_dot(hidden_layer_output, W2,  annotate_dims=annotate_dims)
    hidden_layer_input_2 = an_plus(mult2, b2,  annotate_dims=annotate_dims)

    if annotate_dims:
        print('ho2 = sigmoid(hi2)')
        print('hi3 = ho*W3 + b3')

    hidden_layer_output_2 = an_sigmoid(hidden_layer_input_2, annotate_dims=annotate_dims)

    mult3 = an_dot(hidden_layer_output_2, W3,  annotate_dims=annotate_dims)
    hidden_layer_input_3 = an_plus(mult3, b3,  annotate_dims=annotate_dims)

    if annotate_dims:
        print('ho3 = sigmoid(hi3)')
        print('oi = ho*W4 + b4')
    
    hidden_layer_output_3 = an_sigmoid(hidden_layer_input_3, annotate_dims=annotate_dims)
    mult4 = an_dot(hidden_layer_output_3, W4,  annotate_dims=annotate_dims)
    output_layer_input = an_plus(mult4, _BaseV4,  annotate_dims=annotate_dims)

    if annotate_dims:
        print('oo = sigmoid(oi)')
    output_layer_output = an_sigmoid(output_layer_input, annotate_dims=annotate_dims)
    
    return output_layer_output

def forwardpropagation_cat_one_hidden_layer(X:np.ndarray, W1:np.ndarray, b1:np.ndarray, W2:np.ndarray, b2:np.ndarray, capture_min_max=False, annotate_dims=False):
    if annotate_dims:
        print('FORWARD PROPAGATION')
        print('hi = X*W1 + b1')

    if capture_min_max:
        global_min_max_values(X)
        global_min_max_values(W1)
        global_min_max_values(b1)
        global_min_max_values(W2)
        global_min_max_values(b2)

    mult1 = an_dot(X, W1, capture_min_max=capture_min_max, annotate_dims=annotate_dims)
    if capture_min_max:
        global_min_max_values(mult1)
    hidden_layer_input = an_plus(an_dot(X, W1), b1, capture_min_max=capture_min_max, annotate_dims=annotate_dims)

    if capture_min_max:
        global_min_max_values(hidden_layer_input)
    if annotate_dims:
        print('ho = sigmoid(hi)')
        print('oi = ho*W2 + b2')

    hidden_layer_output = an_sigmoid(hidden_layer_input, capture_min_max=capture_min_max, annotate_dims=annotate_dims)
    mult2 = an_dot(hidden_layer_output, W2, capture_min_max=capture_min_max, annotate_dims=annotate_dims)
    if capture_min_max:
        global_min_max_values(mult2)
        global_min_max_values(hidden_layer_output)


    output_layer_input = an_plus(mult2, b2, capture_min_max=capture_min_max, annotate_dims=annotate_dims)
    if capture_min_max:
        global_min_max_values(output_layer_input)

    if annotate_dims:
        print('oo = softmax(oi)')
    output_layer_output = an_softmax(output_layer_input, capture_min_max=capture_min_max, annotate_dims=annotate_dims)

    if capture_min_max:
        global_min_max_values(output_layer_output)

    return output_layer_output



def forwardpropagation_cat_two_hidden_layer(X:np.ndarray, W1:np.ndarray, b1:np.ndarray, W2:np.ndarray, b2:np.ndarray, W3:np.ndarray, b3:np.ndarray, annotate_dims=False):
    if annotate_dims:
        print('FORWARD PROPAGATION')
        print('hi = X*W1 + b1')

    mult1 = an_dot(X, W1, annotate_dims=annotate_dims)

    hidden_layer_input = an_plus(mult1, b1, annotate_dims=annotate_dims)

    if annotate_dims:
        print('ho = sigmoid(hi)')
        print('hi2 = ho*W2 + b2')

    hidden_layer_output = an_sigmoid(hidden_layer_input, annotate_dims=annotate_dims)
    mult2 = an_dot(hidden_layer_output, W2,  annotate_dims=annotate_dims)
    hidden_layer_input_2 = an_plus(mult2, b2,  annotate_dims=annotate_dims)

    if annotate_dims:
        print('ho2 = sigmoid(hi2)')
        print('oi = ho*W3 + b3')

    hidden_layer_output_2 = an_sigmoid(hidden_layer_input_2, annotate_dims=annotate_dims)

    mult3 = an_dot(hidden_layer_output_2, W3,  annotate_dims=annotate_dims)
    output_layer_input = an_plus(mult3, b3,  annotate_dims=annotate_dims)

    if annotate_dims:
        print('oo = softmax(oi)')
    output_layer_output = an_softmax(output_layer_input, annotate_dims=annotate_dims)

    return output_layer_output


def forwardpropagation_cat_three_hidden_layer(X:np.ndarray, W1:np.ndarray, b1:np.ndarray, W2:np.ndarray, b2:np.ndarray,  W3:np.ndarray, b3:np.ndarray,  W4:np.ndarray, b4:np.ndarray,annotate_dims=False):
    if annotate_dims:
        print('FORWARD PROPAGATION')
        print('hi = X*W1 + b1')

    mult1 = an_dot(X, W1, annotate_dims=annotate_dims)

    hidden_layer_input = an_plus(mult1, b1, annotate_dims=annotate_dims)

    if annotate_dims:
        print('ho = sigmoid(hi)')
        print('hi2 = ho*W2 + b2')

    hidden_layer_output = an_sigmoid(hidden_layer_input, annotate_dims=annotate_dims)
    mult2 = an_dot(hidden_layer_output, W2,  annotate_dims=annotate_dims)
    hidden_layer_input_2 = an_plus(mult2, b2,  annotate_dims=annotate_dims)

    if annotate_dims:
        print('ho2 = sigmoid(hi2)')
        print('oi = ho*W3 + b3')

    hidden_layer_output_2 = an_sigmoid(hidden_layer_input_2, annotate_dims=annotate_dims)

    mult3 = an_dot(hidden_layer_output_2, W3,  annotate_dims=annotate_dims)
    hidden_layer_input_3 = an_plus(mult3, b3,  annotate_dims=annotate_dims)

    if annotate_dims:
        print('ho3 = sigmoid(hi3)')
        print('oi = ho*W4 + b4')
    
    hidden_layer_output_3 = an_sigmoid(hidden_layer_input_3, annotate_dims=annotate_dims)
    mult4 = an_dot(hidden_layer_output_3, W4,  annotate_dims=annotate_dims)
    output_layer_input = an_plus(mult4, b4,  annotate_dims=annotate_dims)

    if annotate_dims:
        print('oo = softmax(oi)')
    output_layer_output = an_softmax(output_layer_input, annotate_dims=annotate_dims)


    return output_layer_output
