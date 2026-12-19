import utils

def parse_input(inp):
    inp = utils.split_and_strip(inp)
    seed = inp[0][6:]
    start = int(inp[1][16:])
    length = int(inp[2][17:])
    return seed, start, length

def p1(inp):
    seed, start, length = parse_input(inp)
    s = seed
    i = 0

    while len(s) + i < start + length:
        s += s[:i+1][::-1]
        s = s[1:]
        i += 1
        print(s)

    return s[start-i-1:start-i-1+length]

def p2(inp):
    seed, start, length = parse_input(inp)
    s = seed
    i = 0
    start += 100000000000000

    while len(s) + i < start + length:
        s += s[:i+1][::-1]
        s = s[1:]
        i += 1

    return s[start-i-1:start-i-1+length]