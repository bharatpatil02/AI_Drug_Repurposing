from gensim.models import KeyedVectors

model = KeyedVectors.load_word2vec_format(
    "data/embeddings/node_embeddings.txt"
)

VALID_DRUGS = {
    "Aspirin",
    "Ibuprofen",
    "Metformin",
    "Atorvastatin",
    "Paracetamol"
}

def recommend_drugs(disease, top_n=3):

    disease = disease.replace(" ", "_")

    try:

        results = model.most_similar(
            disease,
            topn=20
        )

        recommendations = []

        for node, score in results:

            if node in VALID_DRUGS and score > 0.30:

                recommendations.append({
                    "drug": node,
                    "score": round(score * 100, 2)
                })

        recommendations.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        return recommendations[:top_n]

    except KeyError:

        return []