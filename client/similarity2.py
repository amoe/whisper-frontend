import argparse

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pdb
import subtitle_repository
from munge import munge

print("Initializing")

parser = argparse.ArgumentParser()
parser.add_argument('-v', "--verbose", action='store_true')
parser.add_argument('top_k', type=int)
args = parser.parse_args()


repository = subtitle_repository.SubtitleRepository()

target_document = 'Y:/foo/bar.mp4'
#corpus = repository.get_by_path_match('%')
corpus = repository.get_by_language('fr');
print("Corpus size:", len(corpus))
corpus = [(path, munge(content)) for path, content in corpus]

target_index = [path for path, content in corpus].index(target_document)


print("Doing NLP")

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform([content for path, content in corpus])

similarity_scores = cosine_similarity(tfidf_matrix[target_index], tfidf_matrix[:-1])

# Find the index of the most similar document
k = args.top_k

# Get the indices of the top k most similar documents
top_k_indices = np.argsort(similarity_scores[0])[::-1][:k]

# Output the top k similar documents and their scores
for index in top_k_indices:
    print("Index is:", corpus[index][0])
    if args.verbose:
        print("Similarity score:", similarity_scores[0][index])
