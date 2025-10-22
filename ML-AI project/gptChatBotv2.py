import numpy as np
import nltk
import random
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.corpus import wordnet
import os

# File containing conversation history
conversation_file = 'conversations.txt'

def load_conversations() -> list:
    """Load conversations from a text file."""
    if os.path.exists(conversation_file):
        with open(conversation_file, 'r', errors='ignore') as f:
            raw_doc = f.read().lower()
        return nltk.sent_tokenize(raw_doc)
    return []

# Download necessary NLTK resources
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger')
nltk.download('maxent_ne_chunker')
nltk.download('words')

# Lemmatizer initialization
lemmer = nltk.stem.WordNetLemmatizer()

def LemTokens(tokens: list) -> list:
    """Lemmatize tokens."""
    return [lemmer.lemmatize(token) for token in tokens]

remove_punc_dict = dict((ord(punct), None) for punct in string.punctuation)

def LemNormalize(text: str) -> list:
    """Normalize and tokenize text."""
    tokens = LemTokens(nltk.word_tokenize(text.lower().translate(remove_punc_dict)))
    return [token for token in tokens if len(token) > 2]  # Remove short words

# Greeting inputs and responses
greet_inputs = {'hello', 'wassap', 'hi', 'how are you', 'how is it going', 'hello there'}
greet_responses = ['Hi!', 'Hey!', 'Hey there!']

def greet(sentence: str) -> str:
    """Check if the input is a greeting."""
    for word in sentence.split():
        if word.lower() in greet_inputs:
            return random.choice(greet_responses)
    return None

def bot_name_response(user_response: str) -> str:
    """Handle bot name-related responses."""
    if "your name" in user_response or "who are you" in user_response:
        return "I am MedHelp, your assistant. How can I help you today?"
    return None

def get_synonyms(word: str) -> set:
    """Fetch synonyms for a word."""
    synonyms = set()
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            synonyms.add(lemma.name())
    return synonyms

def expand_synonyms(sentence: str) -> str:
    """Expand a sentence by replacing words with their synonyms."""
    tokens = LemNormalize(sentence)
    expanded_sentence = []
    for word in tokens:
        synonyms = get_synonyms(word)
        expanded_sentence.append(random.choice(list(synonyms)) if synonyms else word)
    return ' '.join(expanded_sentence)

def generate_markov_model(conversations: list) -> dict:
    """Create a Markov Chain model from conversation data."""
    words = [word for sentence in conversations for word in LemNormalize(sentence)]
    markov_model = {}
    for i in range(len(words) - 1):
        if words[i] not in markov_model:
            markov_model[words[i]] = [words[i + 1]]
        else:
            markov_model[words[i]].append(words[i + 1])
    return markov_model

def generate_sentence(markov_model: dict, length: int = 10) -> str:
    """Generate a sentence using the Markov Chain model."""
    word = random.choice(list(markov_model.keys()))
    sentence = [word]
    for _ in range(length - 1):
        next_word = random.choice(markov_model.get(word, [""]))
        sentence.append(next_word)
        word = next_word
    return " ".join(sentence)

def handle_specific_intents(user_response: str) -> str:
    """Handle specific intents."""
    if "how are you" in user_response or "how's it going" in user_response:
        return "I'm doing great, thank you for asking!"
    elif "who is the ceo of apple" in user_response or "ceo of apple" in user_response:
        return "The current CEO of Apple is Tim Cook."
    return None

def update_conversations(user_response: str, bot_response: str) -> None:
    """Update the conversation log."""
    with open(conversation_file, 'a', errors='ignore') as f:
        f.write(f"User: {user_response}\n")
        f.write(f"Bot: {bot_response}\n")
        f.write("\n")

def response(user_response: str, markov_model: dict) -> str:
    """Generate a bot response."""
    specific_response = handle_specific_intents(user_response)
    if specific_response:
        return specific_response
    expanded_input = expand_synonyms(user_response)
    return generate_sentence(markov_model)

# Initialize the Markov model
sentence_tokens = load_conversations()
markov_model = generate_markov_model(sentence_tokens)

# Chatbot interaction loop
print('Hello! I am MedHelp, your assistant. Type "bye" to exit.')
while True:
    try:
        user_response = input('You: ').strip().lower()
        if not user_response:
            print("Bot: Please type something.")
            continue
        if user_response == 'bye':
            print("Bot: Goodbye! Take care.")
            break
        elif user_response in {'thanks', 'thank you'}:
            print("Bot: You are welcome!")
        else:
            greet_response = greet(user_response)
            name_response = bot_name_response(user_response)
            if greet_response:
                print('Bot:', greet_response)
            elif name_response:
                print('Bot:', name_response)
            else:
                bot_reply = response(user_response, markov_model)
                print('Bot:', bot_reply)
                update_conversations(user_response, bot_reply)
    except Exception as e:
        print(f"Bot: Oops, something went wrong. Error: {str(e)}")
