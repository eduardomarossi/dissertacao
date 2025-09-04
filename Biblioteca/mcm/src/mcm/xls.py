from mcm.fixed import FixedWidthPrecision
import numpy as np


def quartus_convert_to_sim_array(fw: FixedWidthPrecision, x: np.ndarray):
    c_str = ""
    for i in range(len(x)):
        new_val = str(fw.convert(float(x[i]), 'hex'))
        c_str += (new_val[2:]).zfill(int(fw.width/4))
    return c_str[::-1]

def xls_convert_to_sim_array(fw: FixedWidthPrecision, x: np.ndarray):
    c_str = '['

    for i in range(len(x)):
        new_val = fw.convert(float(x[i]), 'hex')[2:]
        if i == len(x) - 1:
            c_str += f'bits[{fw.width}]:0x{new_val}]\n'
        else:
            c_str += f'bits[{fw.width}]:0x{new_val}, '
    return c_str