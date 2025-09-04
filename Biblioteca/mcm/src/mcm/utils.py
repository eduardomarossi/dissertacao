import re


def sim_get_first_value(sim_line):
    p = re.search(r'bits\[[0-9]+\]:0x([0-9a-fA-F_]+)', sim_line)
    if p is None:
        raise ValueError("Invalid simulation line format: " + sim_line)
    return p.group(1).replace('_', '')



