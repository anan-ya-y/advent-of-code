import utils

def is_possible(s, length):
    if length == 0:
        return False
    repeat_unit = s[:length]
    repeat_unit_ptr = 0

    for unit in s[length:]:
        if unit == repeat_unit[repeat_unit_ptr]:
            pass
        elif unit == "?":
            pass
        elif repeat_unit[repeat_unit_ptr] == '?':
            repeat_unit = repeat_unit[:repeat_unit_ptr] + unit + repeat_unit[repeat_unit_ptr+1:]
        else:
            return False

        repeat_unit_ptr += 1
        repeat_unit_ptr %= length
    return True



def p1(inp):
    inputs = utils.split_and_strip(inp)
    s = 0
    for inp in inputs:
        for j in range(len(inp)+1):
            if is_possible(inp, j):
                s += j
                break

    return s

def p2(inp):
    inputs = utils.split_and_strip(inp)
    inputs = "".join(inputs)
    return p1(inputs)
                
