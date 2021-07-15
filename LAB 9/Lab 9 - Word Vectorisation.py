# Vectorisation  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
'''
Word Embeddings or Word vectorization is a methodology in NLP to map words or 
phrases from vocabulary to a corresponding vector of real numbers which used 
to find word predictions, word similarities/semantics. 

The process of converting words into numbers are called Vectorization.
'''
sample = ['problem of evil', 'evil queen', 'horizon problem']
print("\nText: ", sample)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ ")


# Count Vectorizer ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
print("\nCount Vectorizer ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

from sklearn.feature_extraction.text import CountVectorizer
count_vectorizer  = CountVectorizer()
# count_vectorizer  = CountVectorizer(lowercase=True, stop_words='english')

count_vectorizer.fit(sample)
print('\nVocabulary: \n', count_vectorizer.vocabulary_)

X_train_counts = count_vectorizer.fit_transform(sample).toarray()
print("\n", X_train_counts)


# Tfidf Vectorizer ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
print("\nTfidf Vectorizer ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

from sklearn.feature_extraction.text import TfidfVectorizer
TFIDF_vectorizer = TfidfVectorizer()
# TFIDF_vectorizer = TfidfVectorizer(lowercase=True, stop_words='english')

TFIDF_vectorizer.fit(sample)
print('\nVocabulary: \n', TFIDF_vectorizer.vocabulary_)

X = TFIDF_vectorizer.fit_transform(sample)
print("\n", X)

'''
Online Sources
https://datascience.stackexchange.com/questions/25581/what-is-the-difference-between-countvectorizer-token-counts-and-tfidftransformer
https://towardsdatascience.com/natural-language-processing-count-vectorization-with-scikit-learn-e7804269bb5e
'''