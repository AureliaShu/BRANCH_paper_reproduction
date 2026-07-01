import json
import networkx as nx
import matplotlib.pyplot as plt
def visualize_graph(graph):
    with open("graph.json") as f:
        graph = json.load(f)
    G = nx.DiGraph()

    for child, parents in graph.items():
        for parent in parents:
            G.add_edge(parent, child)
    nx.draw(G, with_labels = True)
    plt.show()