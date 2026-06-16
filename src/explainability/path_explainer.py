import networkx as nx
import pandas as pd

relations = pd.read_csv(
    "data/processed/relations.csv"
)

G = nx.Graph()

for _, row in relations.iterrows():

    G.add_edge(row["drug"], row["gene"])
    G.add_edge(row["gene"], row["disease"])

def explain(drug, disease):

    try:
        path = nx.shortest_path(
            G,
            source=drug,
            target=disease
        )

        return path

    except Exception as e:
        return str(e)

if __name__ == "__main__":

    result = explain(
        "Aspirin",
        "Arthritis"
    )

    print(result)

    