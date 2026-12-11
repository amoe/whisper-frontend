import argparse
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pdb
import subtitle_repository
from munge import munge

def explain_similarity(vectorizer, tfidf_matrix, index_a, index_b, top_n=20):
    """Show the terms contributing most to cosine similarity."""

    a = tfidf_matrix[index_a].toarray()[0]
    b = tfidf_matrix[index_b].toarray()[0]

    contributions = a * b

    feature_names = vectorizer.get_feature_names_out()

    indices = np.argsort(contributions)[::-1][:top_n]

    for i in indices:
        if contributions[i] > 0:
            print(
                f"{feature_names[i]:30s} "
                f"A={a[i]:.4f} "
                f"B={b[i]:.4f} "
                f"contribution={contributions[i]:.5f}"
            )

print("Initializing")

parser = argparse.ArgumentParser()
parser.add_argument('-v', "--verbose", action='store_true')
parser.add_argument('--filter', action='store')
parser.add_argument('--language', action='store')
parser.add_argument('source_pathname', type=str)
parser.add_argument('top_k', type=int)
args = parser.parse_args()


repository = subtitle_repository.SubtitleRepository()

target_document = args.source_pathname

if args.language:
    corpus = repository.get_by_language(args.language)
elif args.filter:
    corpus = repository.get_by_path_match(args.filter)
else:
    raise Exception('need a way to filter matches')
        
print("Corpus size:", len(corpus))

corpus = [(path, munge(content)) for path, content in corpus]

target_index = [path for path, content in corpus].index(target_document)


print("Doing NLP")

vectorizer = TfidfVectorizer(
    min_df=1,   # remove very rare words
    
    # remove very common words -- this is quite tweakable and will effectively
    # remove stopwords
    max_df=0.85,

    # allow bigrams
    ngram_range=(1, 2)    
)
tfidf_matrix = vectorizer.fit_transform([content for path, content in corpus])

similarity_scores = cosine_similarity(tfidf_matrix[target_index], tfidf_matrix[:-1])

# Find the index of the most similar document
k = args.top_k

# Get the indices of the top k most similar documents
top_k_indices = np.argsort(similarity_scores[0])[::-1][:k]

# Output the top k similar documents and their scores
for index in top_k_indices:
    print("Index is:", corpus[index][0])
    print("Similarity score:", similarity_scores[0][index])
    
    if args.verbose:
        explain_similarity(
            vectorizer,
            tfidf_matrix,
            target_index,
            index
        )

