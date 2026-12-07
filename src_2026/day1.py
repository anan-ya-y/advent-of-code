import utils


def main(inp):
    nums = utils.split_and_strip(inp)
    counts = {}
    for n in nums:
        if n in counts:
            counts[n] += 1
        else:
            counts[n] = 1

    count_values = list(counts.values())
    count_values.sort(reverse=True)

    # find the keys that have the highest counts
    top_keys = [k for k, v in counts.items() if v in count_values[:3]]
    bottom_keys = [k for k, v in counts.items() if v in count_values[-3:]]

    return utils.product(map(int, top_keys)), utils.product(map(int, bottom_keys))


