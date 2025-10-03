from constraintsearch import *

region = ['A', 'B', 'C', 'D', 'E']
colors = ['red', 'blue', 'green', 'yellow', 'white']

map_A = {
    'A': ['B', 'E', 'D'],
    'B': ['A', 'C', 'E'],
    'C': ['B', 'D', 'E'],
    'D': ['A', 'C', 'E'],
    'E': ['A', 'B', 'C', 'D']
}

map_B = {
    'A': ['B', 'E', 'D'],
    'B': ['A', 'C', 'E'],
    'C': ['B', 'D', 'E'],
    'D': ['A', 'F', 'E'],
    'E': ['A', 'B', 'C', 'D'],
}

def constraints(r1, c1, r2, c2):
    return c1 != c2

def make_constraint_graph(adjacency_map, colors):
    return { (x, y): constraints for x in adjacency_map for y in adjacency_map[x] }

def make_domain(region, colors):
    return {r: colors for r in region}

domain = make_domain(region, colors)
constraints = make_constraint_graph(map_A, colors)

cs = ConstraintSearch(domain, constraints)

print(cs.search())

