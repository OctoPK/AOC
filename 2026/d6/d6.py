# part one
import time
from collections import defaultdict
import networkx as nx # package pour la gestion des graphes

main_graph = defaultdict(set)

with open("input") as f:
    for line in f.readlines():
        line = line.strip().rstrip("\n")
        main_node, node = line.split("-")
        for n in node.split(","):
            main_graph[int(main_node)].add(int(n))
            main_graph[int(n)].add(int(main_node))

copy_graph = main_graph.copy()

begin = time.time()
while len(copy_graph) > 1:
    minus_degree = len(min(copy_graph.values(), key=lambda x: len(x)))
    list_node_to_remove = [node for node, edges in copy_graph.items() if len(edges) == minus_degree]
    for node in list_node_to_remove:
        for edge in copy_graph[node]:
            copy_graph[edge].remove(node)
        del copy_graph[node]

centre = next(iter(copy_graph))
print(f"(sans networkx) L'id de la lumière au centre de la grille est : {centre}") # 849
end = time.time()
print(f"Temps {(end - begin)} secondes") # en quelque fraction de secondes

begin = time.time()
g = nx.Graph(main_graph)
print(f"(avec networkx) L'id de la lumière au centre de la grille est : {nx.center(g)[0]}") # fait exactement la même chose que le code au dessus mais avec un package externe
end = time.time()
print(f"Temps {(end - begin)} secondes") # en moins de 2 secondes, donc moins optimisé