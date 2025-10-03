import networkx as nx
import matplotlib.pyplot as plt

# Initialize directed graph
G = nx.DiGraph()

# Add nodes and edges based on the given model
data = [
    ("mammal", "subtype", "vertebrate"),
    ("mammal", "subtype", "vertebrate"),
    ("mammal", "likes", "milk"),
    ("man", "subtype", "mammal"),
    ("man", "subtype", "mammal"),
    ("man", "likes", "meat"),
    ("man", "likes", "vegetables"),
    ("man", "hasWeight", 80),
    ("man", "hasWeight", 70),
    ("man", "hasHeight", 1.75),
    ("man", "hasHeight", 1.8),
    ("philosopher", "likes", "philosophy"),
    ("socrates", "member", "man"),
    ("socrates", "member", "philosopher"),
    ("socrates", "professorOf", "philosophy"),
    ("socrates", "professorOf", "mathematics"),
    ("socrates", "professorOf", "mathematics"),
    ("socrates", "professorOf", "mathematics"),
    ("socrates", "hasHeight", 1.75),
    ("socrates", "hasHeight", 1.7),
    ("socrates", "hasHeight", 1.8),
    ("socrates", "hasFather", "sophroniscus"),
    ("socrates", "hasFather", "sophroniscus"),
    ("socrates", "hasFather", "plato"),
    ("socrates", "hasFather", "plato"),
    ("socrates", "hasMother", "phaenarete"),
    ("socrates", "likes", "sophroniscus"),
    ("socrates", "likes", "phaenarete"),
    ("socrates", "likes", "mathematics"),
    ("socrates", "dislikes", "meat"),
    ("plato", "member", "man"),
    ("plato", "professorOf", "philosophy"),
    ("plato", "professorOf", "philosophy"),
    ("aristotle", "hasFather", "ariston"),
    ("aristotle", "member", "man"),
    ("aristotle", "hasFather", "nicomachus"),
]

# Add relationships to the graph
for edge in data:
    G.add_edge(edge[0], edge[2], label=edge[1])

# Define node colors and sizes
node_colors = []
node_sizes = []
for node in G.nodes():
    if node in ["socrates", "plato", "aristotle"]:
        node_colors.append("lightgreen")
        node_sizes.append(3000)
    elif node in ["man", "mammal", "vertebrate"]:
        node_colors.append("lightblue")
        node_sizes.append(2000)
    else:
        node_colors.append("lightcoral")
        node_sizes.append(1000)

# Define edge styles
edge_styles = {
    "subtype": "solid",
    "member": "dashed",
    "likes": "dotted",
    "dislikes": "dashdot",
    "hasWeight": "solid",
    "hasHeight": "solid",
    "professorOf": "dashed",
    "hasFather": "dotted",
    "hasMother": "dotted"
}

# Draw the graph
plt.figure(figsize=(20, 15))
pos = nx.spring_layout(G, seed=42)

# Draw nodes
nx.draw_networkx_nodes(G, pos, node_size=node_sizes, node_color=node_colors)

# Draw edges with different styles
for edge in G.edges(data=True):
    style = edge_styles.get(edge[2]['label'], 'solid')
    nx.draw_networkx_edges(G, pos, edgelist=[(edge[0], edge[1])], style=style, arrowstyle="-|>", arrowsize=20, edge_color="gray")

# Draw labels
nx.draw_networkx_labels(G, pos, font_size=10, font_color="black")

# Draw edge labels
edge_labels = nx.get_edge_attributes(G, 'label')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color="red")

# Display the graph
plt.title("Relational Graph of Socrates' Model", fontsize=16)
plt.axis("off")
plt.show()
