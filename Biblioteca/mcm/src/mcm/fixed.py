import numpy as np

class FixedWidthPrecision:
    def __init__(self, width: int, q: int, signed: bool = True):
        if width % 4 != 0:
            raise ValueError("width must be a multiple of 4")
        self.width = width
        if self.width <= 32:
            self.type = np.uint32
        elif self.width <= 64:
            self.type = np.uint64
        else:
            raise ValueError("Width must be either 32 or 64 bits.")
        self.q = q
        self.signed = signed

    def convert(self, value: float, output_type='dec') -> str:
        new_value = self.type(abs(value) * (2 ** self.q))
        ## complement of two
        if self.signed:
            if value < 0:
                new_value = ~new_value + 1

        if new_value > 2 ** self.width - 1:
            raise OverflowError("Value is too large for the specified width.")
        elif new_value < -2 ** self.width:
            raise OverflowError("Value is too small for the specified width.")

        if output_type == 'dec':
            return str(new_value)
        elif output_type == 'hex':
            return hex(new_value)
        elif output_type == 'bin':
            return bin(new_value)
        else:
            raise ValueError("output_type must be 'dec', 'hex', or 'bin'.")

    def unconvert(self, value, input_type='dec') -> float:
        if input_type == 'dec':
            value = int(value)
        elif input_type == 'hex':
            value = int(value, 16)
        elif input_type == 'bin':
            value = int(value, 2)
        else:
            raise ValueError("input_type must be 'dec', 'hex', or 'bin'.")

        if self.signed:
            if value > 2 ** (self.width - 1) - 1:
                value = value - 2 ** self.width
        new_value =  value / (2 ** self.q)
        return new_value

