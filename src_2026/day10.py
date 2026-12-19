import utils
c = complex

def process_region(region):
    item_to_position = utils.get_complex_space(region, keys="values")
    directions = [c(0, 1), c(1, 0), c(-1, 0), c(0, -1)]
    valid_poses = set(item_to_position["."]).union(set(item_to_position["S"])).union(item_to_position["@"])

    def part1_neighbor_fn(x):
        node, path_to_node = x
        neighbors = []
        for d in directions:
            new_pos = d + node
            if new_pos in valid_poses:
                neighbors.append(new_pos)

        return neighbors

    ## solve part 1
    p1ans = 0
    targets_in_order = []
    for item in item_to_position["@"]:
        total_bfs = utils.bfs_with_neighbor_generator(
            neighbor_generator=part1_neighbor_fn, 
            start_vertex=item, 
            memory_efficient=True
        )
        for targetpos in item_to_position["S"]:
            if targetpos in total_bfs:
                p1ans += total_bfs[targetpos]
                targets_in_order.append(targetpos)


    ### Utilities for part 2 (which rely on stuff solved in part 1)
    single_bfs_to_targets = [
        utils.bfs_with_neighbor_generator(
            neighbor_generator=part1_neighbor_fn,
            start_vertex=t
        )
        for t in targets_in_order
    ]
    def part2_upperbound_priority_fn(x, op=min):
        positions = x
        distances = []
        for i in range(len(positions)):
            bfs_length = single_bfs_to_targets[i][positions[i]]
            distances.append(bfs_length)
        return op(distances)

    
    def part2_neighbor_fn(x, upper_bound=None):
        positions, pathlen = x # nodes are now tuple length number of robots 
        distance_to_targets = [single_bfs_to_targets[i][positions[i]] for i in range(len(positions))]
        neighbors = []
        if upper_bound is not None and pathlen + max(distance_to_targets) > 1 + upper_bound:
            return neighbors
        for d in directions:
            new_checked_positions = []
            for i in range(len(positions)):
                old_pose = positions[i]
                new_pose = positions[i] + d
                new_checked_positions.append(new_pose if new_pose in valid_poses else old_pose)
            if tuple(new_checked_positions) != positions:
                dist_to_target = [single_bfs_to_targets[i][new_checked_positions[i]] for i in range(len(new_checked_positions))]
                if upper_bound is None or max(dist_to_target) + pathlen <= upper_bound:
                    neighbors.append(tuple(new_checked_positions))
        return neighbors


    p2_upper_bound = utils.bfs_with_neighbor_generator(
        neighbor_generator=part2_neighbor_fn, 
        start_vertex=tuple(item_to_position["@"]), 
        target=tuple(targets_in_order),
        priorityfn=lambda x: part2_upperbound_priority_fn(x, op=min),
        memory_efficient=True
    )
    p2_upper_bound = min(p2_upper_bound, \
        utils.bfs_with_neighbor_generator(
            neighbor_generator=part2_neighbor_fn, 
            start_vertex=tuple(item_to_position["@"]), 
            target=tuple(targets_in_order),
            priorityfn=lambda x: part2_upperbound_priority_fn(x, op=sum),
            memory_efficient=True
        )
    )
    print(f"{p2_upper_bound=}")
    
    ### Now solve part 2
    p2_bfs = utils.bfs_with_neighbor_generator(
        neighbor_generator=lambda x: part2_neighbor_fn(x, upper_bound=p2_upper_bound),
        start_vertex=tuple(item_to_position["@"]), 
        target=tuple(targets_in_order), 
        memory_efficient=True
    )
    print(p2_bfs)

    return p1ans, p2_bfs

def main(inp):
    regions = utils.split_and_strip(inp, "\n\n")
    p1 = 1
    p2 = 1
    for r in regions:
        p1ans, p2ans = process_region(r)
        p1 *= p1ans
        p2 *= p2ans
    return p1, p2