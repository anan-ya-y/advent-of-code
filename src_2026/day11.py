import utils
import re

def p1(inp):
    inp = utils.split_and_strip(inp)

    acc = 2026
    for line in inp:
        if "if" in line:
            line += " else acc"

        acc = eval(line[5:])

    return acc

# https://stackoverflow.com/questions/43600878/merging-overlapping-intervals
def merge_intervals(intervals):
    if len(intervals) == 1:
        return intervals
    if len(intervals) == 0:
        return []
    
    intervals = sorted(intervals)
    merged = [intervals[0]]  
    for current in intervals:
        previous = merged[-1]   
        if current[0] <= previous[1]+1:
            previous[1] = max(previous[1], current[1])
        else:
            merged.append(current)
    return merged

def p2(inp):
    inp = utils.split_and_strip(inp)
    reverse_inp = inp[::-1]

    acc = [[2026, 2026]]

    def apply_acc(acc, line):
        suffix = re.findall(r"-*\d+", line)
        suffix = int(suffix[0])
        if "- acc" not in line:
            acc = [[a - suffix, b - suffix] for a, b in acc]
        else:
            acc = [[suffix - b, suffix - a] for a, b in acc]
        return acc
    
    for line in reverse_inp:
        if "if" in line:
            # https://blog.davidemauri.it/post/advent-of-code-2026-day-11/
            # Helped with understanding the interval math ^^ 
            condition = line.split("if")[-1].split("acc")[-1].strip()
            LT = "<" in condition 
            value = int(re.findall(r"-*\d+", condition)[0])
            alternate_acc = apply_acc(acc, line)
            new_acc = []
            for a, b in alternate_acc:
                start, end = a, b
                if LT:
                    end = min(b, value-1)
                else:
                    start = max(a, value+1)
                if start <= end:
                    new_acc.append([start, end])

            non_running_acc = []
            for a, b in acc:
                start, end = a, b
                if LT:
                    start = max(a, value)
                else:
                    end = min(b, value)
                if start <= end:
                    non_running_acc.append([start, end])
            acc = non_running_acc + new_acc
        else:
            acc = apply_acc(acc, line)

        acc = merge_intervals(acc)

    n_items = [b-a+1 for a, b in acc]
    return sum(n_items)