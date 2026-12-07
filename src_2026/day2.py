import utils


def p1(inp):
    papertape = "oygbvr"
    dist = 0
    for i in inp:
        pos = papertape.index(i)
        dist += (pos + 1)
        if pos + 1 != len(papertape):
            papertape = papertape[pos+1:] + papertape[:pos+1]
    return dist


def p2(inp):
    # Implementation for part 2
    pass