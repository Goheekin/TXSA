#!/usr/bin/env python
# coding: utf-8

# ## Parse Tree 01

# In[1]:


import nltk

text2 = nltk.CFG.fromstring("""
S -> NP VP 
PP -> P NP 
NP -> Det N | N
VP -> V NP | VP PP | V 
Det -> 'a'
N -> 'I' | 'book'
V -> 'write'
""")
text1 = nltk.tokenize.word_tokenize("I write a book")
print(text1)
parser = nltk.ChartParser(text2)
for tree in parser.parse(text1):
    tree.draw()
print(tree)


# ## Parse Tree 02

# In[2]:


import nltk

groucho_grammar = nltk.CFG.fromstring("""
S -> NP VP 
PP -> P NP 
NP -> Det N | Det N PP | 'I' 
VP -> V NP | VP PP 
Det -> 'an' | 'my' 
N -> 'elephant' | 'pajamas' 
V -> 'shot' 
P -> 'in' 
""")

sent = ['I', 'shot', 'an', 'elephant', 'in', 'my', 'pajamas']
parser = nltk.ChartParser(groucho_grammar)
for tree in parser.parse(sent):
    tree.draw()
    print(tree)


# ## Parse Tree 03

# In[2]:


import nltk

text2 = nltk.CFG.fromstring("""
S -> NP VP 
PP -> P NP 
NP -> Det N | PP NP | Det N PP
VP -> V NP | VP PP | V 
N -> 'Alice' | 'Bob'
V -> 'loves'
Det -> 
P -> 
""")
text1 = nltk.tokenize.word_tokenize("Alice loves Bob")
print(text1)
print()
parser = nltk.ChartParser(text2)
for tree in parser.parse(text1):
    tree.draw()
    print(tree)

# ~~~~~~~~~~~~~~~~~~~~ Another way of writing the code ~~~~~~~~~~~~~~~~~~~~ 

import nltk

text2 = nltk.CFG.fromstring("""
S -> NP VP 
NP -> N
VP -> V NP | VP PP | V 
N -> 'Alice' | 'Bob'
V -> 'loves'
""")
text1 = nltk.tokenize.word_tokenize("Alice loves Bob")
print(text1)
print()
parser = nltk.ChartParser(text2)
for tree in parser.parse(text1):
   print(tree)
tree.draw()


# ## Parse Tree 04 – Adjective Phrase

# The little bear saw the fine fat trout in the brook
# 
# Clue:
# NP --> DT Nom
# ~~~~~~~~~~~~~
# Nom --> Adj N | Adj Adj N

# In[4]:


import nltk
text2 = nltk.CFG.fromstring("""
S -> NP VP 
PP -> P NP 
NP -> Det N | Det N PP | Det Nom | 'the'
VP -> V NP | VP PP 
Nom -> Adj N | Adj Adj N
Det -> 'the'
N -> 'bear' | 'trout' | 'brook'
V -> 'saw' 
P -> 'in' 
Adj -> 'little' | 'fine' | 'fat'
""")

text1 = nltk.tokenize.word_tokenize("the little bear saw the fine fat trout in the brook")
print(text1)
print()
parser = nltk.ChartParser(text2)
for tree1 in parser.parse(text1):
    tree1.draw()
print(tree1)


# ## Parse Tree 05 – Adjective Phrase

# In[5]:


import nltk
grammar2 = nltk.CFG.fromstring("""
S  -> NP VP
NP -> Det Nom | Det N 
Nom -> Adj Nom | N
VP -> V Adj | V NP | V | V NP PP
PP -> P NP
Det -> 'the'
N -> 'bear' | 'squirrel'
Adj  -> 'angry' | 'frightened' |  'little'
V ->  'chased' 
""")

sent = ['the', 'angry', 'bear', 'chased', 'the', 'frightened', 'little', 'squirrel']
parser = nltk.ChartParser(grammar2)
for tree in parser.parse(sent):
    tree.draw()
print(tree)


# ## Parse Tree 06 – Adverb Phrases (AdvP)

# In[6]:


import nltk

sentence = "Ken snores very loudly"

gram = nltk.CFG.fromstring("""
S -> NP VP
NP -> N
VP -> V ADV
N -> 'Ken'
V -> 'snores'
DEG -> 'very'
ADV -> DEG ADV | 'loudly'
""")

token = nltk.tokenize.word_tokenize(sentence)
print(token)
parser = nltk.ChartParser(gram)
for tree in parser.parse(token):
    tree.draw()
print(tree)


# In[7]:


import nltk
from nltk.tokenize import word_tokenize

sents = [
    "unfortunately the cat killed the mouse",
    "the cat unfortunately killed the mouse",
    "the cat killed the mouse unfortunately"
]

grammar = nltk.CFG.fromstring("""
S -> ADV NP VP | NP VP
NP -> DT N
VP -> ADV VP | VP ADV | V NP
DT -> 'the'
N -> 'cat' | 'mouse'
V -> 'killed'
ADV -> 'unfortunately'
""")

parser = nltk.ChartParser(grammar)

for sent in sents:
    print(sent)
    for tree in parser.parse(word_tokenize(sent)):
        tree.draw()
    print(tree)

