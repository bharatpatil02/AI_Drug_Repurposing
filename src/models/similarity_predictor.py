from gensim.models import KeyedVectors

model = KeyedVectors.load_word2vec_format(
    "data/embeddings/node_embeddings.txt"
)

def find_similar(node):

    node = node.replace(" ", "_")

    try:
        return model.most_similar(
            node,
            topn=5
        )

    except KeyError:
        return "Node not found"

if __name__ == "__main__":

    print(
        find_similar("Arthritis")
    )

    