import numpy as np
import nltk
import random
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.corpus import wordnet
import os

# Reading conversations from the text file
conversation_file = 'conversations.txt'

def load_conversations():
    if os.path.exists(conversation_file):
        with open(conversation_file, 'r', errors='ignore') as f:
            raw_doc = f.read().lower()
        return nltk.sent_tokenize(raw_doc)
    else:
        return []

# Initializing conversation data
sentence_tokens = load_conversations()

# Downloading necessary NLTK resources
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger_eng')
nltk.download('maxent_ne_chunker')
nltk.download('words')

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

# Greeting inputs and responses
greet_inputs = ('hello', 'wassap', 'hi', 'how are you', 'how is it going', 'hello there')
greet_responses = ('Hi!', 'Hey!', 'Hey there!')

def greet(sentence):
    for word in sentence.split():
        if word.lower() in greet_inputs:
            return random.choice(greet_responses)

# Bot name response
def bot_name_response(user_response):
    if "your name" in user_response or "who are you" in user_response:
        return "I am MedHelp, your assistant. How can I help you today?"
    return None

# Synonym Handling using WordNet
def get_synonyms(word):
    synonyms = set()
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            synonyms.add(lemma.name())
    return synonyms

# Expand sentence to handle synonyms
def expand_synonyms(sentence):
    tokens = LemNormalize(sentence)
    expanded_sentence = []
    for word in tokens:
        synonyms = get_synonyms(word)
        if synonyms:
            expanded_sentence.append(random.choice(list(synonyms)))
        else:
            expanded_sentence.append(word)
    return ' '.join(expanded_sentence)

# Markov Chain Model for Sentence Generation
def generate_markov_model(conversations):
    words = [word for sentence in conversations for word in LemNormalize(sentence)]
    markov_model = {}
    
    for i in range(len(words) - 1):
        if words[i] not in markov_model:
            markov_model[words[i]] = [words[i + 1]]
        else:
            markov_model[words[i]].append(words[i + 1])
    
    return markov_model

# Generate a new sentence based on Markov Chain
def generate_sentence(markov_model, length=10):
    word = random.choice(list(markov_model.keys()))
    sentence = [word]
    
    for _ in range(length - 1):
        next_word = random.choice(markov_model.get(word, [""]))
        sentence.append(next_word)
        word = next_word
    
    return " ".join(sentence)

# NER using NLTK
def named_entity_recognition(sentence):
    words = nltk.word_tokenize(sentence)
    tagged = nltk.pos_tag(words)
    named_entities = nltk.ne_chunk(tagged)
    return named_entities

# Specific Intent Matching
def handle_specific_intents(user_response):
    if "how are you" in user_response or "how's it going" in user_response:
        return "I'm doing great, thank you for asking!"
    elif "who is the ceo of apple" in user_response or "ceo of apple" in user_response:
        return "The current CEO of Apple is Tim Cook."
    return None

# Update conversation data by saving new input-response pairs
def update_conversations(user_response, bot_response):
    with open(conversation_file, 'a', errors='ignore') as f:
        f.write(f"User: {user_response}\n")
        f.write(f"Bot: {bot_response}\n")
        f.write("\n")

# Generate response using Markov Chain and Synonym Expansion
def response(user_response, markov_model):
    robo_response = ''
    
    # Check for specific intents first
    specific_response = handle_specific_intents(user_response)
    if specific_response:
        return specific_response
    
    # Expand the user input for synonym handling
    expanded_input = expand_synonyms(user_response)
    
    # Markov Chain generation for new sentences
    robo_response = generate_sentence(markov_model)
    
    # Add the user input and bot response to conversation data
    update_conversations(user_response, robo_response)
        
    return robo_response

# Initialize Markov Model with conversation data
markov_model = generate_markov_model(sentence_tokens)

# Main interaction loop
print('Hello! I am MedHelp, your assistant. Type "bye" to exit.')
flag = True
while flag:
    try:
        user_response = input('You: ').lower().strip()
        
        if user_response:
            if user_response == 'bye':
                flag = False
                print('Bot: Goodbye! Take care.')
            elif user_response in ['thank you', 'thanks']:
                print('Bot: You are welcome!')
            else:
                # Handle greeting or name responses
                greet_response = greet(user_response)
                name_response = bot_name_response(user_response)
                if greet_response:
                    print('Bot:', greet_response)
                elif name_response:
                    print('Bot:', name_response)
                else:
                    print('Bot:', response(user_response, markov_model))
        else:
            print("Bot: I didn't catch that. Please type something.")
    except Exception as e:
        print("Bot: Oops, something went wrong. Please try again.")
