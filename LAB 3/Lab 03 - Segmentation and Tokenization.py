# In[1]: Sentence Segmentation


from nltk.tokenize import sent_tokenize

sampleText = "This programme is designed to provide students with knowledge and applied skills in data science, big data analytics and business intelligence. It aims to develop analytical and investigative knowledge and skills using data science tools and techniques, and to enhance data science knowledge and critical interpretation skills. Students will understand the impact of data science upon modern processes and businesses, be able to identify, and implement specific tools, practices, features and techniques to enhance the analysis of data."

Sentences = sent_tokenize(sampleText)

print("There are ", len(Sentences), "sentences in this text\n")

counter = 0
for sent in Sentences:
    counter+=1
    print(counter,".",sent,"\n")



# In[2]: Word tokenization


from nltk.tokenize import word_tokenize

sampleText = "This programme is designed to provide students with knowledge and applied skills in data science, big data analytics and business intelligence. It aims to develop analytical and investigative knowledge and skills using data science tools and techniques, and to enhance data science knowledge and critical interpretation skills. Students will understand the impact of data science upon modern processes and businesses, be able to identify, and implement specific tools, practices, features and techniques to enhance the analysis of data."

Tokens = word_tokenize(sampleText)

print("There are ", len(Tokens), "tokens in this text\n")

counter = 0
for w in Tokens:
    counter+=1
    print(counter,".",w)
    
# To print all the tokens
print(Tokens)  
print()

# Use nltk.Text() to create a text list from the tokens list.
import nltk    
Tokenstext = nltk.Text(Tokens)
print(Tokenstext[0:len(Tokenstext)])




# In[3]: Accessing Text from the Web


from urllib.request import urlopen
from nltk.tokenize import sent_tokenize, word_tokenize

url = "http://www.gutenberg.org/files/2554/2554-0.txt"

sampleText = urlopen(url).read().decode('utf8')
print(len(sampleText))

'''
To get text out of HTML we will use a Python library called BeautifulSoup, available from the website below:
http://www.crummy.com/software/BeautifulSoup/
'''
from bs4 import BeautifulSoup
textTokenx = BeautifulSoup(sampleText).get_text()
print(len(textTokenx))



# In[4]: Open a file from MyComputer


text = open('D:/APU/TXSA-CT107-3-3/LAB/sample01.txt')
sampleText = text.read()
print(sampleText)

import pandas as pd
text_csv = pd.read_csv('D:/APU/TXSA-CT107-3-3/LAB/opinion_dataset.csv')
print(text_csv)


# In[5]: Sentence Tokenisation


import nltk
text = "This programme is designed to provide students with knowledge and applied skills in data science, big data analytics and business intelligence. It aims to develop analytical and investigative knowledge and skills using data science tools and techniques, and to enhance data science knowledge and critical interpretation skills. Students will understand the impact of data science upon modern processes and businesses, be able to identify, and implement specific tools, practices, features and techniques to enhance the analysis of data."
sentencetokens = nltk.tokenize.sent_tokenize(text)

print("\nTotal number of sentences in this text corpus is",len(sentencetokens))

for i in sentencetokens:
    print("\n",i)



# In[6]: Word Tokenisation


import nltk
text = "Clairson International Corp. said it-expects to report a net loss for its second quarter ended March 26 and doesn’t expect to meet analysts’ profit estimates of $3.9 to $4 million, or 76 cents a share to 79 cents a share, for its year ending Sept. 24."
wordtokens = text.split(' ')
print("Tokenisation using split function ~~~~~~~~~~~~~~~ ")
print(wordtokens)
print("\nTokenisation using nltk word tokenise function ~~~~~~~~~~~~~~~ ")
print(nltk.tokenize.word_tokenize(text))
print("\nTokenisation using textblob ~~~~~~~~~~~~~~~ ")
from textblob import TextBlob
tokens = TextBlob(text)
print(tokens.words)


# In[8]: Removing Stop Words & punctuation


import nltk, string
import wordcloud
import matplotlib.pyplot as plt

text = "This programme is designed to provide students with knowledge and applied skills in data science, big data analytics and business intelligence. It aims to develop analytical and investigative knowledge and skills using data science tools and techniques, and to enhance data science knowledge and critical interpretation skills. Students will understand the impact of data science upon modern processes and businesses, be able to identify, and implement specific tools, practices, features and techniques to enhance the analysis of data."
text_lower = text.lower()
wordtokens = nltk.tokenize.word_tokenize(text_lower)
print(wordtokens)

print("\nTotal number of words in this text corpus is ",len(wordtokens))

stopTokens = nltk.corpus.stopwords.words("english") + list(string.punctuation)
filteredTokens = []

for w in wordtokens:
    if w not in stopTokens :
        filteredTokens.append(w)

print("There are", len(filteredTokens), "words in this text after removing stop words\n")
print(filteredTokens)

print("\n", stopTokens)

# word count / bag of words
print(wordtokens.count("skills"))

fdist1 = nltk.FreqDist(filteredTokens)
print("\n",fdist1.most_common())

# Display the generated word cloud
word_cloud = wordcloud.WordCloud(background_color='white').generate(text)
plt.figure(figsize = (15, 8), facecolor = None) 
plt.imshow(word_cloud) 
plt.axis("off") 
plt.tight_layout(pad = 0) 
plt.show() 

