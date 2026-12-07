import utils

def to_oct(x):
    binary = bin(int(x))
    binary = str(binary)[2:]
    padded_length = 3* (len(binary) // 3 + (1 if len(binary) % 3 != 0 else 0))
    binary_padded = binary.rjust(padded_length, "0")
    ans = ""
    for i in range(padded_length-3, -1, -3):
        digit = int(binary_padded[i:i+3], 2)
        ans = str(digit) + ans

    return ans

def bksp(x):
    return x[:-1]

def process_input(inp):
    inp = utils.split_by_whitespace(inp)
    inp = [i.replace("[", "").replace("]", "") for i in inp]
    inp = [i for i in inp if i != '']

    operations = []
    for a in range(len(inp)):
        i = inp[a]
        if i.isdigit():
            f = lambda x, i=i: x+i
        if i[0] == "*":
            f = lambda x, i=i: str(int(x) * int(i[1:]))
        if i[0] == "/":
            f = lambda x, i=i: str(int(x) // int(i[1:]))
        if "->" in i:
            A, B = i.split("->")
            f = lambda x, A=A, B=B: x.replace(A, B)
        if i == "oct":
            f = to_oct
        if i == "bksp":
            f = bksp

        operations.append(f)
    return operations

def solve(operations):
    x = "0"
    for o in operations:
        if '' == x:
            continue
        x = o(x)
    return x


def p1(inp):
    operations = process_input(inp)

    numbers = set()
    for a in operations:
        for b in operations:
            for c in operations:
                x = solve([a, b, c])
                if x != '':
                    numbers.add(int(x))

    return sum([int(x) for x in numbers if x != ''])

def bfs(operations):
    visited = set()
    q = [('0', x) for x in operations] # current number, next operation

    while len(q) != 0:
        item = q.pop(0)

        num, op = item
        new_num = op(num)

        if new_num == '':
            continue
        if int(new_num) in visited:
            continue
        if int(new_num) >= 9999:
            continue
            
        visited.add(int(new_num))

        for o in operations:
            q.append((new_num, o))

    return visited


def p2(inp):
    operations = process_input(inp)
    numbers = bfs(operations)
    return sum([int(x) for x in numbers if x != ''])


