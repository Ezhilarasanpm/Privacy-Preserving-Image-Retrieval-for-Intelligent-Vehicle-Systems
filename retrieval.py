import numpy as np

def cosine_similarity(vec1, vec2):
    dot_product = np.dot(vec1, vec2)
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    return dot_product / (norm1 * norm2)

def find_similar(query_feature_path, stored_feature_path):
    query_vec = np.load(query_feature_path)
    stored_vec = np.load(stored_feature_path)

    similarity = cosine_similarity(query_vec, stored_vec)

    print("Similarity Score:", similarity)

    if similarity > 0.8:
        print("Images are similar!")
    else:
        print("Images are NOT similar.")
