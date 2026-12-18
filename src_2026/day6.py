import utils
import numpy as np
import math
c = complex

def parse_input(inp):
    edges = []
    for i in inp:
        fr, to = i.split("-")
        to = to.split(",")
        edges.append((int(fr), [int(x) for x in to]))

    return edges

def get_neighbor_graph(edges):
    graph = {}
    for e in edges:
        fr, to = e
        if fr not in graph:
            graph[fr] = []
        for t in to:
            if t not in graph:
                graph[t] = []

            graph[fr].append(t)
            graph[t].append(fr)

    return graph

       
def p1(inp):
    inp = utils.split_and_strip(inp)
    edges = parse_input(inp)
    graph = get_neighbor_graph(edges)

    # center point should be equidistant from corners. 
    corners = [x for x in graph.keys() if len(graph[x]) == 2]
    assert len(corners) == 4, ""

    corner_bfs_results = []
    for c in corners:
        result = utils.bfs_with_neighbors(
            neighbors=graph, 
            start_vertex=c
        )
        corner_bfs_results.append(result)

    for node in corner_bfs_results[0].keys():
        distances = [c[node] for c in corner_bfs_results]
        if len(set(distances)) == 1:
            return node       

    return -1

def get_xy_coords(graph, corners, grid_width, node_id):
    bfs_distances = utils.bfs_with_neighbors(
        neighbors=graph, 
        start_vertex=node_id
    )
    corner0 = bfs_distances[corners[0]]
    corner1 = bfs_distances[[c for c in corners if utils.bfs_with_neighbors(graph, corners[0], c) == grid_width][0]]

    y = (corner0 + corner1 - grid_width) / 2
    x = corner0-y
    assert int(x) == x and int(y) == y, ""
    return [int(x), int(y), 1]

def p2(inp):
    def manhattan(a, b):
        return abs(a[0]-b[0]) + abs(a[1]-b[1])
    inp = utils.split_and_strip(inp)
    edges = parse_input(inp)
    graph = get_neighbor_graph(edges)
    grid_width = int(math.sqrt(len(graph)))-1

    corners = [x for x in graph.keys() if len(graph[x]) == 2]
    assert len(corners) == 4, ""

    node1_gt = [11,20] if len(edges) < 100 else [47,30]
    node2_gt = [10,22] if len(edges) < 100 else [29,59]
    node3_gt = [12,20] if len(edges) < 100 else [56,35]

    target_node = 7 if len(edges) < 100 else 2026

    xy = get_xy_coords(graph, corners, grid_width, target_node)
    node1_xy = get_xy_coords(graph, corners, grid_width, 1)
    node2_xy = get_xy_coords(graph, corners, grid_width, 2)
    node3_xy = get_xy_coords(graph, corners, grid_width, 3)

    A = np.array([
        node1_xy, 
        node2_xy, 
        node3_xy
    ])
    b = np.array([node1_gt, node2_gt, node3_gt])

    x = np.linalg.solve(A, b)
    ans = xy@x
    return f"{int(ans[0])},{int(ans[1])}"



    # ans = []
    # for x in range(min(Ax, Bx, Cx) - grid_width, max(Ax, Bx, Cx) + grid_width):
    #     for y in range(min(Ay, By, Cy) - grid_width, max(Ay, By, Cy) + grid_width):
    #         pose = (x, y)
    #         if manhattan(pose, node1_gt) != bfs_from_node1:
    #             continue
    #         if manhattan(pose, node2_gt) != bfs_from_node2:
    #             continue
    #         if manhattan(pose, node3_gt) != bfs_from_node3:
    #             continue
    #         if manhattan(pose, corners)
    #         ans.append((x, y))

    # print(ans)
    return -1



    # A = np.array([
    #     [1, 0, 0, 1, 0, 0], 
    #     [0, 1, 0, 0, 1, 0],
    #     [0, 0, 1, 0, 0, 1],
    #     [-1,1, 0, 0, 0, 0],
    #     [0, 0, 0,-1, 1, 0],
    #     [-1,0, 1, 0, 0, 0],
    #     [0, 0, 0, -1, 0, 1],
    #     [0, -1, 1, 0, 0, 0],
    #     [0, 0, 0, 0, -1, 1]
    # ])
    # b = [bfs_from_node1, bfs_from_node2, bfs_from_node3, Bx-Ax, By-Ay, Cx-Ax, Cy-Ay, Cx-Bx, Cy-By]

    # x = np.linalg.lstsq(A, b)

    # print(A)
    # print(b)

    # print(x)