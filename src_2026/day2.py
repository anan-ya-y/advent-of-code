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
    new_inp = ""
    d = {}
    for i in "rvbgyo":
        d[i] = inp.count(i)
        new_inp += i*d[i]
    return p1(new_inp)