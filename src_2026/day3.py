import utils
c = complex

def p1(inp):
    poses = utils.get_complex_space(inp, 'values')
    locations = poses["#"] # these should already be sorted by row
    locations = [loc for loc in sorted(locations, key=lambda x:x.real)]

    nsquares = 0
    for i in range(len(locations)):
        for j in range(i+1, len(locations)):
            # are i and j in the same row?
            if locations[i].real != locations[j].real:
                continue

            first, second = locations[i], locations[j]

            # distance between them
            dist = (first - second)
            dist = int(abs(dist.real) + abs(dist.imag))

            third = first + c(dist, 0)
            fourth = second + c(dist, 0)

            if first in locations and \
                second in locations and \
                third in locations and \
                fourth in locations:
                nsquares += 1

    return nsquares


def print_square(locs):
    for i in range(6):
        for j in range(6):
            if c(i, j) in locs:
                print("#", end="")
            else:
                print(".", end="")
        print("")

def p2(inp):
    poses = utils.get_complex_space(inp, 'values')
    locations = poses["#"] # these should already be sorted by row
    locations = [loc for loc in sorted(locations, key=lambda x:x.real)]

    nsquares = 0
    square = set()
    for i in range(len(locations)):
        for j in range(i+1, len(locations)):
            first, second = locations[i], locations[j]

            # distance between them
            dist = (first - second)
            dist_imag = abs(dist.imag)
            dist_real = abs(dist.real)

            third = first + c(dist_imag, dist_real)
            fourth = second + c(dist_imag, dist_real)

            diag1 = first-fourth
            diag2 = second-third


            arr = [first, second, third, fourth]
            arr.sort(key=lambda x:x.real)
            arr.sort(key=lambda x:x.imag)
            arr = tuple(arr)
            if arr in square:
                continue    

            # repeat squares
            if first in [second, third, fourth] or \
                second in [first, third, fourth] or \
                third in [first, second, fourth]:
                continue

            if not ( (diag1.real == diag2.imag) or (diag2.real == diag1.imag) ):
                continue

            if first in locations and \
                second in locations and \
                third in locations and \
                fourth in locations:

                square.add(arr)
                nsquares += 1
    return nsquares

