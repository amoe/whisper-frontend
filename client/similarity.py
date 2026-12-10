import pdb
import os
import os.path
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

corpus = []

# Sample documents
for path in sorted(os.listdir('corpus')):
    full = os.path.join('corpus', path)
    with open(full, 'r') as f:
        content = f.read()
    corpus.append((full, content))


target_doc_path = '/home/amoe/306.txt'

with open(target_doc_path, 'r') as f:
    target_doc = f.read()


# Create TF-IDF vectorizer and fit it on the combined documents
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform([content for path, content in corpus])

# Compute cosine similarity between the existing document and the corpus
# this returns an ndarray 
similarity_scores = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])

# Find the index of the most similar document
k = 3

# Get the indices of the top k most similar documents
top_k_indices = np.argsort(similarity_scores[0])[::-1][:k]

# Output the top k similar documents and their scores
for index in top_k_indices:
    print("Index is:", corpus[index][0])
    print("Similarity score:", similarity_scores[0][index])
