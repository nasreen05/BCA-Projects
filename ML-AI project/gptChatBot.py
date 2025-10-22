import numpy as np
import nltk
import random
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Reading conversations from the text file
f = open('conversations.txt', 'r', errors='ignore')
raw_doc = f.read()
raw_doc = raw_doc.lower()

# Downloading necessary NLTK resources
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('omw-1.4')

# Sentence and word tokenization
sentence_tokens = nltk.sent_tokenize(raw_doc)
word_tokens = nltk.word_tokenize(raw_doc)

# Lemmatizer initialization
lemmer = nltk.stem.WordNetLemmatizer()

def LemTokens(tokens):
    return [lemmer.lemmatize(token) for token in tokens]

# Removing punctuation
remove_punc_dict = dict((ord(punct), None) for punct in string.punctuation)

def LemNormalize(text):
    tokens = LemTokens(nltk.word_tokenize(text.lower().translate(remove_punc_dict)))
    tokens = [token for token in tokens if len(token) > 2]  # Removing short words
    return tokens

# Greetings input and response mapping
greet_inputs = ('hello', 'wassap', 'hi', 'how are you')
greet_responses = ('hi', 'Hey', 'Hey there!')

def greet(sentence):
    for word in sentence.split():
        if word.lower() in greet_inputs:
            return random.choice(greet_responses)

# Response generation function
def response(user_response):
    robo1_response = ''
    
    TfidfVec = TfidfVectorizer(tokenizer=LemNormalize, stop_words='english', token_pattern=None)
    tfidf = TfidfVec.fit_transform(sentence_tokens)
    
    user_input_tfidf = TfidfVec.transform([user_response])
    vals = cosine_similarity(user_input_tfidf, tfidf)
    
    idx = vals.argsort()[0][-2]  # Find the closest matching sentence
    flat = vals.flatten()
    flat.sort()
    req_tfidf = flat[-2]
    
    # Adjusting threshold for response quality
    if req_tfidf < 0.3:
        robo1_response = 'I am sorry. I did not understand that. Can you please rephrase or ask something else?'
    else:
        robo1_response = sentence_tokens[idx]
        
    return robo1_response

# Main loop for interaction
flag = True
print('Hello! I am the Learning Bot')
while flag:
    user_response = input('You: ').lower()

    if user_response != 'bye':
        if user_response in ['thank you', 'thanks']:
            flag = False
            print('Bot: You are welcome!')
        else:
            greet_response = greet(user_response)
            if greet_response is not None:
                print('Bot:', greet_response)
            else:
                sentence_tokens.append(user_response)  # Include user input for context
                print('Bot:', response(user_response))
                sentence_tokens.remove(user_response)  # Remove user input after generating the response
    else:
        flag = False
        print('Bot: Goodbye!')
