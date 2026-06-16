import pandas as pd
import networkx as nx
from pyvis.network import Network

G = nx.Graph()

relations = pd.read_csv(
    "data/processed/relations.csv"
)

for _, row in relations.iterrows():

    G.add_edge(row["drug"], row["gene"])
    G.add_edge(row["gene"], row["disease"])

net = Network(
    height="750px",
    width="100%"
)

net.from_nx(G)

net.write_html("knowledge_graph.html")

print("Graph saved successfully!")

