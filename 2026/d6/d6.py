# part one
from collections import defaultdict

graph = defaultdict(set)

with open("exemple") as f:
    for line in f.readlines():
        line = line.strip().rstrip("\n")
        main_node, node = line.split("-")
        for n in node.split(","):
            graph[int(main_node)].add(int(n))
            graph[int(n)].add(int(main_node))
