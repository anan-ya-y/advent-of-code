import utils
c = complex
VALUE = "VALUE"
FROM = "FROM"
BETWEEN = "BETWEEN"

def parse_input(inp):
    inp = utils.split_and_strip(inp)
    operations = {}
    for line in inp:
        splitted = line.split(" is ")
        target = splitted[0]
        if target not in operations:
            operations[target] = []
        value = None
        if "at" in splitted[1]:
            value = splitted[1][3:]
            value = value.split(",")
            value = c(int(value[0]), int(value[1]))
            value = (VALUE, value)
        if "from" in splitted[1]:
            fr, to = splitted[1].split(" from ")
            fr = tuple(map(int, fr.split(",")))
            fr = c(fr[0], fr[1])
            value = fr, to
            value = (FROM, value)
        if "between" in splitted[1]:
            value = splitted[1][8:]
            value = value.split(" and ")
            value = (BETWEEN, (value[0], value[1]))
        operations[target].append(value)
    return operations

# return the key for the instruction that contains the target
def find_instruction(values, target):
    for key, instructions in values.items():
        for val in instructions:
            if val[0] == VALUE:
                continue
            if target in val[1]:
                return key, val
    return None

def main(inp):
    values = parse_input(inp)

    def solve(target):
        print("solving ", target)
        value = values[target][0]

        if value[0] == VALUE:
            return value[1]
        if value[0] == FROM:
            increment, fr = value[1]
            ans = increment + solve(fr)
        else:
            # value[0] == BETWEEN
            a, b = value[1]
            ans = (solve(a) + solve(b)) / 2
        values[target] = [(VALUE, ans)]
        return ans

    # def reverse_solve(target):
    #     # find the instruction with target in it
    #     if target in values:
    #         return solve(target)
    #     header, instruction = find_instruction(values, target)
    #     if instruction[0] == BETWEEN:
    #         ans = 2 * reverse_solve(header) - reverse_solve(instruction[1][0])
    #     elif instruction[0] == FROM:
    #         increment, fr = instruction[1]
    #         ans = reverse_solve(header) - increment
    #     values[target] = [(VALUE, ans)]
    #     return ans

    p1 = solve("SHOVEL")
    p1_ans = f"{int(p1.real)},{int(p1.imag)}"
    print("---")
    # p2 = reverse_solve("X")
    # p2_ans = f"{int(p2.real)},{int(p2.imag)}"

    return p1_ans, None #p2_ans