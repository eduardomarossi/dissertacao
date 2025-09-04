import numpy as np
from mcm.fixed import FixedWidthPrecision
from mcm.genc import generate_matrice_constant


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))


def lut_sigmoid_generate(fw: FixedWidthPrecision, min_value: float, max_value: float, dropoff_bits: int):
    fractional_bits = fw.q
    c_str = ''
    resolution = 2 ** (-fractional_bits)

    lut_dropoff_bits = dropoff_bits
    lut_resolution = resolution * (2 ** lut_dropoff_bits)

    lut_max_value = max_value
    lut_min_value = min_value
    lut_size = int((lut_max_value - lut_min_value) / lut_resolution) + 1
    c_str += ('#define LUT_RESOLUTION ' + str(lut_resolution)) + '\n'
    c_str += ('#define LUT_SIZE ' + str(lut_size))+ '\n'
    lut = [0] * lut_size

    for i in range(lut_size):
        curr_value = lut_min_value + i * lut_resolution
        # print('i: ', i)
        # print('curr_value: ', curr_value)
        lut[i] = sigmoid(curr_value)

    c_str += ("""
fixed sigmoid(fixed x) {
    if(x > fixed("""+str(max_value)+""")) {
        return fixed(1.0);
    } else if(x < fixed("""+str(min_value)+""")) {
        return fixed(0.0);
    }
    """)
    c_str += (generate_matrice_constant('lut', np.array(lut))) + '\n'
    c_str +=("""
    int p = (x / fixed(LUT_RESOLUTION)).to_int();
    return lut[(LUT_SIZE / 2) + p];
}""")
    return c_str
