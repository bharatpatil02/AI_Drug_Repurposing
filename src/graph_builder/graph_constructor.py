import pandas as pd
import networkx as nx

G = nx.Graph()

relations = pd.read_csv(
    "data/processed/relations.csv"
)

for _, row in relations.iterrows():

    drug = row["drug"]
    gene = row["gene"]
    disease = row["disease"]

    G.add_node(drug, type="Drug")
    G.add_node(gene, type="Gene")
    G.add_node(disease, type="Disease")

    G.add_edge(drug, gene)
    G.add_edge(gene, disease)

print("Nodes:", G.number_of_nodes())
print("Edges:", G.number_of_edges())

