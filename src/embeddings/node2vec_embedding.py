import pandas as pd
import networkx as nx
from node2vec import Node2Vec

relations = pd.read_csv(
    "data/processed/relations.csv"
)

G = nx.Graph()

for _, row in relations.iterrows():

    drug = str(row["drug"]).replace(" ", "_")
    gene = str(row["gene"]).replace(" ", "_")
    disease = str(row["disease"]).replace(" ", "_")

    G.add_edge(drug, gene)
    G.add_edge(gene, disease)

node2vec = Node2Vec(
    G,
    dimensions=64,
    walk_length=10,
    num_walks=100,
    workers=1
)

model = node2vec.fit(
    window=5,
    min_count=1
)

model.wv.save_word2vec_format(
    "data/embeddings/node_embeddings.txt"
)

print("Embeddings generated successfully!")

