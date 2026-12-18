import utils
import numpy as np
c = complex

import matplotlib.pyplot as plt
import networkx as nx


def parse_input(inp):
    edges = []
    node_ids = set()
    for i in inp:
        fr, to = i.split("-")
        to = to.split(",")
        edges.append((int(fr), [int(x) for x in to]))
        node_ids.add(fr)
        node_ids = node_ids.union(set(to))

    node_ids = set([int(x) for x in node_ids])
    return edges, node_ids

def create_matrix(edges, nnodes):
    adj_matrix = np.zeros((nnodes, nnodes))
    adjidx_to_id = {}
    id_to_adjidx = {}
    nodecounter = 0

    for i in edges:
        fr, to = i
        if fr not in id_to_adjidx:
            adjidx_to_id[nodecounter] = fr
            id_to_adjidx[fr] = nodecounter
            nodecounter += 1


        for t in to:
            if t not in id_to_adjidx:
                adjidx_to_id[nodecounter] = t
                id_to_adjidx[t] = nodecounter
                nodecounter += 1

            fr_idx = id_to_adjidx[fr]
            t_idx = id_to_adjidx[t]
            adj_matrix[fr_idx, t_idx] = 1
            adj_matrix[t_idx, fr_idx] = 1

    return adj_matrix, adjidx_to_id

def remove_edges(adj_matrix):
    sums = np.sum(adj_matrix, axis=0)
    outside = np.where(sums <= 3)[0]
    adj_matrix[outside, :] = 0
    adj_matrix[:, outside] = 0
    return adj_matrix

def num_fours(adj_matrix):
    sums = np.sum(adj_matrix, axis=0)
    unique, counts = np.unique(sums, return_counts=True)
    return dict(zip(unique, counts))[4]

       
def p1(inp):
    inp = utils.split_and_strip(inp)
    items, node_ids = parse_input(inp)
    adj_matrix, adjidx_to_id = create_matrix(items, len(node_ids))
    
    while num_fours(adj_matrix) != 1:
        adj_matrix = remove_edges(adj_matrix)

    center = np.where(np.sum(adj_matrix, axis=0) == 4)[0][0]
    return adjidx_to_id[center] #+1 because it's all 1 indexed

def create_neighbor_graph(adj_matrix):
    graph = {}
    for i in range(len(adj_matrix)):
        neighbors = np.where(adj_matrix[i] == 1)[0]
        graph[i+1] = [int(x+1) for x in neighbors]

    return graph


def get_2026(neighbor_graph, id_to_adjidx, coord_1, coord_2, coord_3):

    

    
def p2(inp):
    inp = utils.split_and_strip(inp)
    items, node_ids = parse_input(inp)
    adj_matrix, adjidx_to_id = create_matrix(items, len(node_ids))
    id_to_adjidx = {v:k for k, v in adjidx_to_id.items()}
    graph = create_neighbor_graph(adj_matrix)
    coordinates = get_2026(graph, id_to_adjidx, (47, 30), (29, 59), (56, 35))

    adjidx_1 = id_to_adjidx[1]
    adjidx_2 = id_to_adjidx[2]
    adjidx_3 = id_to_adjidx[3]

    A = np.array([
        [coordinates[adjidx_1].real, coordinates[adjidx_1].imag, 1], 
        [coordinates[adjidx_2].real, coordinates[adjidx_2].imag, 1], 
        [coordinates[adjidx_3].real, coordinates[adjidx_3].imag, 1], 
    ])

    b = np.array([
        [47, 30], 
        [29, 59], 
        [56, 35]
    ]) if len(node_ids) > 100 else \
        np.array([
        [11,20], 
        [10,22], 
        [12,20]
    ])
    
    x = np.linalg.solve(A, b)
    adjidx_2026 = id_to_adjidx[2026 if len(node_ids) > 100 else 7]
    print(np.array([[coordinates[adjidx_2026].real, coordinates[adjidx_2026].imag, 1]]) @ x)


    print(coordinates[adjidx_1])
    print(coordinates[adjidx_2])
    print(coordinates[adjidx_3])
    print(b)
    print(coordinates[adjidx_2026])


