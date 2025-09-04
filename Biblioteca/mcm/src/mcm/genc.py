import numpy as np

def matmul(a: list[list[float]], b: list[list[float]]):
    if len(a[0]) != len(b):
        raise ValueError("The number of columns in the first matrix must be equal to the number of rows in the second matrix.")

    c = [[0 for _ in range(len(b[0]))] for _ in range(len(a))]
    for i in range(len(a)):
        for j in range(len(b[0])):
            c[i][j] = 0
            for k in range(len(b)):
                c[i][j] += a[i][k] * b[k][j]
    return c

def matmul_c_generator(var_a, var_b, var_result: str, a_row_size: int, a_col_size: int, b_row_size:int, b_col_size: int) -> str:
    if a_col_size != b_row_size:
        raise ValueError("The number of columns in the first matrix must be equal to the number of rows in the second matrix.")

    if a_row_size == 1:
        return matmul_c_generator_one_row(var_a, var_b, var_result, a_col_size, b_row_size, b_col_size)
    c_code = f'fixed {var_result}[{a_row_size}][{b_col_size}];\n\n'
    c_code +=  '#pragma hls_unroll yes\n'
    c_code += f'for(int i = 0; i < {a_row_size}; i++) {{\n'
    c_code +=  '    #pragma hls_unroll yes\n'
    c_code += f'    for(int j = 0; j < {b_col_size}; j++) {{\n'
    c_code += f'        {var_result}[i][j] = 0;\n'
    c_code +=  '        #pragma hls_unroll yes\n'
    c_code += f'        for(int k = 0; k < {b_row_size}; k++) {{\n'
    c_code += f'            {var_result}[i][j] += {var_a}[i][k] * {var_b}[k][j];\n'
    c_code += f'        }}\n'
    c_code += f'    }}\n'
    c_code += f'}}\n'
    return c_code


def matmul_c_generator_one_row(var_a, var_b, var_result: str, a_col_size: int, b_row_size:int, b_col_size: int) -> str:
    if a_col_size != b_row_size:
        raise ValueError("The number of columns in the first matrix must be equal to the number of rows in the second matrix.")
    if b_col_size == 1:
        return matmul_c_generator_one_row_one_col(var_a, var_b, var_result, a_col_size, b_row_size, b_col_size)
    c_code = f'fixed {var_result}[{b_col_size}];\n\n'
    c_code +=  '#pragma hls_unroll yes\n'
    c_code += f'    for(int j = 0; j < {b_col_size}; j++) {{\n'
    c_code += f'        {var_result}[j] = 0;\n'
    c_code +=  '        #pragma hls_unroll yes\n'
    c_code += f'        for(int k = 0; k < {b_row_size}; k++) {{\n'
    c_code += f'            {var_result}[j] += {var_a}[k] * {var_b}[k][j];\n'
    c_code += f'        }}\n'
    c_code += f'    }}\n'
    return c_code


def matmul_c_generator_one_row_one_col(var_a, var_b, var_result: str, a_col_size: int, b_row_size:int, b_col_size: int) -> str:
    if a_col_size != b_row_size:
        raise ValueError("The number of columns in the first matrix must be equal to the number of rows in the second matrix.")

    c_code = f'fixed {var_result};\n\n'
    c_code += f'        {var_result} = 0;\n'
    c_code +=  '        #pragma hls_unroll yes\n'
    c_code += f'        for(int k = 0; k < {b_row_size}; k++) {{\n'
    c_code += f'            {var_result} += {var_a}[k] * {var_b}[k];\n'
    c_code += f'        }}\n'
    return c_code



def matadd_c_generator_same_size(var_a, var_b, var_result: str, a_row_size: int, a_col_size: int, b_row_size:int, b_col_size: int, result_var_decl) -> str:
    if a_row_size == 1:
        return matadd_c_generator_same_size_one_row(var_a, var_b, var_result, a_col_size, b_row_size, b_col_size, result_var_decl)
    if result_var_decl:
        c_code = f'fixed {var_result}[{a_row_size}][{b_col_size}];\n\n'
    else:
        c_code = ''
    c_code +=  '#pragma hls_unroll yes\n'
    c_code += f'for(int i = 0; i < {a_row_size}; i++) {{\n'
    c_code +=      '#pragma hls_unroll yes\n'
    c_code += f'    for(int j = 0; j < {a_col_size}; j++) {{\n'
    c_code += f'        {var_result}[i][j] = {var_a}[i][j] + {var_b}[i][j];\n'
    c_code += f'    }}\n'
    c_code += f'}}\n'
    return c_code


def matadd_c_generator_same_size_one_row(var_a, var_b, var_result: str, a_col_size: int, b_row_size:int, b_col_size: int, result_var_decl) -> str:
    if b_col_size == 1:
        return matadd_c_generator_same_size_one_row_one_col(var_a, var_b, var_result, a_col_size, b_row_size, b_col_size, result_var_decl)
    if result_var_decl:
        c_code = f'fixed {var_result}[{b_col_size}];\n\n'
    else: 
        c_code = ''
    c_code +=      '#pragma hls_unroll yes\n'
    c_code += f'    for(int j = 0; j < {a_col_size}; j++) {{\n'
    c_code += f'        {var_result}[j] = {var_a}[j] + {var_b}[j];\n'
    c_code += f'    }}\n'
    return c_code

def matadd_c_generator_same_size_one_row_one_col(var_a, var_b, var_result: str, a_col_size: int, b_row_size:int, b_col_size: int, result_var_decl) -> str:
    if result_var_decl:
        c_code = f'fixed {var_result};\n\n'
    else: 
        c_code = ''
    c_code += f'{var_result} = {var_a} + {var_b};\n'
    return c_code

def matadd_c_generator_same_col_size(var_a, var_b, var_result: str, a_row_size: int, a_col_size: int, b_row_size:int, b_col_size: int, result_var_decl) -> str:
    if a_row_size == 1:
        return matadd_c_generator_same_col_size_one_row(var_a, var_b, var_result, a_col_size, b_row_size, b_col_size, result_var_decl)
    if result_var_decl:
        c_code = f'fixed {var_result}[{a_row_size}][{b_col_size}];\n\n'
    else:
        c_code = ''
    c_code +=  '#pragma hls_unroll yes\n'
    c_code += f'for(int i = 0; i < {a_row_size}; i++) {{\n'
    c_code +=       '#pragma hls_unroll yes\n'
    c_code += f'    for(int j = 0; j < {a_col_size}; j++) {{\n'
    c_code += f'        {var_result}[i][j] = {var_a}[i][j] + {var_b}[0][j];\n'
    c_code += f'    }}\n'
    c_code += f'}}\n'
    return c_code


def matadd_c_generator_same_col_size_one_row(var_a, var_b, var_result: str, a_col_size: int, b_row_size:int, b_col_size: int, result_var_decl) -> str:
    if result_var_decl:
        c_code = f'fixed {var_result}[{b_col_size}];\n\n'
    else:
        c_code = ''
    c_code +=       '#pragma hls_unroll yes\n'
    c_code += f'    for(int j = 0; j < {a_col_size}; j++) {{\n'
    c_code += f'        {var_result}[j] = {var_a}[j] + {var_b}[0][j];\n'
    c_code += f'}}\n'
    return c_code

def matadd_c_generator_same_row_size(var_a, var_b, var_result: str, a_row_size: int, a_col_size: int, b_row_size:int, b_col_size: int, result_var_decl) -> str:
    if a_row_size == 1:
        return matadd_c_generator_same_row_size_one_row(var_a, var_b, var_result, a_col_size, b_row_size, b_col_size, result_var_decl)
    if result_var_decl:
        c_code = f'fixed {var_result}[{a_row_size}][{b_col_size}];\n\n'
    else:
        c_code = ''
    c_code +=  '#pragma hls_unroll yes\n'
    c_code += f'for(int i = 0; i < {a_row_size}; i++) {{\n'
    c_code +=      '#pragma hls_unroll yes\n'
    c_code += f'    for(int j = 0; j < {a_col_size}; j++) {{\n'
    c_code += f'        {var_result}[i][j] = {var_a}[i][j] + {var_b}[i][0];\n'
    c_code += f'    }}\n'
    c_code += f'}}\n'
    return c_code

def matadd_c_generator_same_row_size_one_row(var_a, var_b, var_result: str, a_row_size: int, a_col_size: int, b_row_size:int, b_col_size: int, result_var_decl: bool=True) -> str:
    if result_var_decl:
        c_code = f'fixed {var_result}[{b_col_size}];\n\n'
    else:
        c_code = ''
    c_code +=  '#pragma hls_unroll yes\n'
    c_code += f'    for(int j = 0; j < {a_col_size}; j++) {{\n'
    c_code += f'        {var_result}[j] = {var_a}[j] + {var_b}[0];\n'
    c_code += f'    }}\n'
    return c_code

def matadd_c_generator_constant_size(var_a, var_b, var_result: str, a_row_size: int, a_col_size: int, b_row_size:int, b_col_size: int, result_var_decl: bool=True) -> str:
    if a_row_size == 1:
        return matadd_c_generator_constant_size_one_row(var_a, var_b, var_result, a_col_size, b_row_size, b_col_size)
    if result_var_decl:
        c_code = f'fixed {var_result}[{a_row_size}][{b_col_size}];\n\n'
    else:
        c_code = ''
    c_code +=  '#pragma hls_unroll yes\n'
    c_code += f'for(int i = 0; i < {a_row_size}; i++) {{\n'
    c_code +=      '#pragma hls_unroll yes\n'
    c_code += f'    for(int j = 0; j < {a_col_size}; j++) {{\n'
    c_code += f'        {var_result}[i][j] = {var_a}[i][j] + {var_b}[0][0];\n'
    c_code += f'    }}\n'
    c_code += f'}}\n'
    return c_code


def matadd_c_generator_constant_size_one_row(var_a, var_b, var_result: str, a_col_size: int, b_row_size:int, b_col_size: int, result_var_decl: bool=True) -> str:
    if result_var_decl:
        c_code = f'fixed {var_result}[{b_col_size}];\n\n'
    else: 
        c_code = ''
    c_code +=      '#pragma hls_unroll yes\n'
    c_code += f'    for(int j = 0; j < {a_col_size}; j++) {{\n'
    c_code += f'        {var_result}[j] = {var_a}[j] + {var_b}[0][0];\n'
    c_code += f'    }}\n'
    return c_code

def matprint(var_a, a_row_size: int, a_col_size: int) -> str:
    c_code = f'for(int i = 0; i < {a_row_size}; i++) {{\n'
    c_code += f'    printf("{var_a} = ");\n'
    c_code += f'    for(int j = 0; j < {a_col_size}; j++) {{\n'
    c_code += f'        printf("%.4f  ", {var_a}[i][j]);\n'
    c_code += f'    }}\n'
    c_code += f'    printf("");\n'
    c_code += f'}}\n'
    return c_code


def matsigmoid_c_generator(var_a, var_result: str, a_row_size: int, a_col_size: int) -> str:
    if a_row_size == 1:
        return matsigmoid_c_generator_one_row(var_a, var_result, a_col_size)
    #1 / (1 + np.exp(-x))
    c_code = f'fixed {var_result}[{a_row_size}][{a_col_size}];\n\n'
    c_code +=  '#pragma hls_unroll yes\n'
    c_code += f'for(int i = 0; i < {a_row_size}; i++) {{\n'
    c_code +=      '#pragma hls_unroll yes\n'
    c_code += f'    for(int j = 0; j < {a_col_size}; j++) {{\n'
    c_code += f'        {var_result}[i][j] = sigmoid({var_a}[i][j]);\n'
    c_code += f'    }}\n'
    c_code += f'}}\n'
    return c_code


def matsigmoid_c_generator_one_row(var_a, var_result: str, a_col_size: int) -> str:
    if a_col_size == 1:
        return matsigmoid_c_generator_one_row_one_col(var_a, var_result, a_col_size)
    c_code = f'fixed {var_result}[{a_col_size}];\n\n'
    c_code +=      '#pragma hls_unroll yes\n'
    c_code += f'    for(int j = 0; j < {a_col_size}; j++) {{\n'
    c_code += f'        {var_result}[j] = sigmoid({var_a}[j]);\n'
    c_code += f'    }}\n'
    return c_code

def matsigmoid_c_generator_one_row_one_col(var_a, var_result: str, a_col_size: int) -> str:
    c_code = f'fixed {var_result};\n\n'
    c_code += f'{var_result} = sigmoid({var_a});\n'
    return c_code

def matsoftmax_cfunc_generator(mlp_output_layer) -> str:
    return """uint8_t softmax(fixed x["""+ str(mlp_output_layer) + """])
{
    uint8_t max_pos = 0;
    fixed max_val = -99.00;

    #pragma hls_unroll yes
    for (uint8_t j = 0; j < """+str(mlp_output_layer)+"""; j++) {
        if(x[j] > max_val) {
            max_val = x[j];
            max_pos = j;
        }
    }
    return max_pos;
}
"""

def matsoftmax_c_generator(var_a, var_result: str) -> str:
    c_code = f'uint8_t {var_result};\n\n'
    c_code += f'{var_result} = softmax({var_a});\n'
    return c_code

def matadd_c_generator(var_a, var_b, var_result: str, a_row_size: int, a_col_size: int, b_row_size:int, b_col_size: int,  result_var_decl: bool=True) -> str:
    if a_col_size == b_col_size and a_row_size == b_row_size:
        return matadd_c_generator_same_size(var_a, var_b, var_result, a_row_size, a_col_size, b_row_size, b_col_size, result_var_decl)

    if a_col_size == b_col_size:
        # soma as colunas em cada linha
        if b_row_size > a_row_size:
            var_c = var_a
            c_row_size = a_row_size

            var_a = var_b
            a_row_size = b_row_size

            var_b = var_c
            b_row_size = c_row_size

        return matadd_c_generator_same_col_size(var_a, var_b, var_result, a_row_size, a_col_size, b_row_size, b_col_size, result_var_decl)

    if a_row_size == b_row_size:
        if b_col_size > a_col_size:
            var_c = var_a
            c_col_size = a_col_size

            var_a = var_b
            a_col_size = b_col_size

            var_b = var_c
            b_col_size = c_col_size

        return matadd_c_generator_same_row_size(var_a, var_b, var_result, a_row_size, a_col_size, b_row_size,
                                                b_col_size, result_var_decl)

    if b_col_size == 1 and b_row_size == 1:
        return matadd_c_generator_constant_size(var_a, var_b, var_result, a_row_size, a_col_size, b_row_size,
                                                b_col_size, result_var_decl)


def generate_matrice_constant(name, W1):
    if len(W1.shape) == 1:
        W1 = np.expand_dims(W1, axis=0)
    if W1.shape[0] == 1:
        return generate_matrice_constant_one_row(name, W1[0])
    elif W1.shape[0] > 1 and W1.shape[1] == 1:
        W1 = W1.reshape(-1)
        return generate_matrice_constant_one_row(name, W1)
    elif W1.shape[1] == 1:
        return generate_matrice_constant(name, W1[1])
    c_code = f'fixed {name}[{W1.shape[0]}][{W1.shape[1]}] = {{\n'
    for i in range(len(W1)):
        c_code += '    {'
        for j in range(len(W1[0])):
            c_code += f'{W1[i][j]}, '
        c_code = c_code[:-2] + '},\n'
    c_code += '};\n'
    return c_code


def generate_matrice_constant_one_row(name, W1):
    if W1.shape[0] == 1:
        return generate_matrice_constant_one_el(name, W1)
    c_code = f'fixed {name}[{W1.shape[0]}] = {{\n'
    for i in range(len(W1)):
        c_code += f'{W1[i]}, '
    c_code += '};\n'
    return c_code

def generate_matrice_constant_one_el(name, W1):
    c_code = f'fixed {name} = {W1[0]};\n'
    return c_code