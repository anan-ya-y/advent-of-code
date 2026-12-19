import utils
c=complex

def parse_input(inp):
    inp = utils.split_and_strip(inp, "\n\n")
    recursive = {}
    explicit = {}
    for i in range(0, len(inp), 3):
        roomname = inp[i][6]
        recursive_item = utils.split_and_strip(inp[i+1])
        explicit_item = utils.split_and_strip(inp[i+2])
        recursive[roomname] = recursive_item
        explicit[roomname] = explicit_item
    return recursive, explicit


def to_base_n(x, n, nbits):
    return str(utils.to_base_n(x, n)).rjust(nbits, "0")


def p1(inp):
    recursive, explicit = parse_input(inp)
    nrecursive_layers = 8
    nbits = nrecursive_layers+1
    layer_size = len(recursive["T"][0])
    total_length = layer_size ** (nbits)

    def get_item_at(x):
        a, b = x.real, x.imag
        a, b = int(a), int(b)
        a_basen = to_base_n(a, layer_size, nbits)
        b_basen = to_base_n(b, layer_size, nbits)

        layer = "T"
        for i in range(nbits):
            a_basen_i = int(a_basen[i])
            b_basen_i = int(b_basen[i])
            if i != nbits - 1:
                layer = recursive[layer][a_basen_i][b_basen_i]
            else:
                layer = explicit[layer][a_basen_i][b_basen_i]
        return layer

    def neighbors(x):
        v, path = x
        if v == "START":
            return [c(k, 0) for k in range(total_length) if get_item_at(c(k, 0)) == "."]
        neighbors = []
        if v.imag == total_length-1:
            neighbors = ["END"]

        # do actual neighbor calcs
        directions = [c(0, 1), c(1, 0), c(-1, 0), c(0, -1)]
        for d in directions:
            new_pos = v + d
            if new_pos.real < 0 or \
                new_pos.imag < 0 or \
                new_pos.real >= total_length or \
                new_pos.imag >= total_length:
                continue
            if get_item_at(new_pos) == ".":
                neighbors.append(new_pos)

        # print(v, neighbors)
        return neighbors

    bfs_output = utils.bfs_with_neighbor_generator(
        neighbor_generator=neighbors, 
        start_vertex="START", 
        target="END", 
        memory_efficient=True
    )

    return bfs_output-2