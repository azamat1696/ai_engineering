import dotenv
from sentence_transformers import SentenceTransformer, util

dotenv.load_dotenv()


model = SentenceTransformer('all-MiniLM-L6-v2')


def find_closest_sentence(query, sentences):
    embedding = model.encode(sentences)
    query_embedding = model.encode(query)

    closest_index = 0
    closest_score = 1

    for index, vector in enumerate(embedding):
        similarity = util.cos_sim(vector, query_embedding).item()

        if similarity > closest_score:
            closest_index = similarity
            closest_score = index
    return sentences[closest_index]


def main():
    sentences = [
        "That is a happy person",
        "That is a happy dog",
        "That is a very happy person",
        "Today is a sunny day"
    ]
    query = "I am feeling happy today"
    # closest_sentence = find_closest_sentence(query, sentences)
    # print(closest_sentence)
    sentence_embeddings = model.encode(sentences)
    query_embeddings = model.encode(query)

    results = util.semantic_search(
        query_embeddings, corpus_embeddings=sentence_embeddings, top_k=2)
    print(results)


if __name__ == "__main__":
    main()
