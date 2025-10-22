import nltk

# Download the tagger
nltk.download('averaged_perceptron_tagger')

# Check if the resource is installed and locate it
try:
    print(nltk.data.find('taggers/averaged_perceptron_tagger'))
except LookupError as e:
    print("Resource not found:", e)

# Test the `pos_tag` function
words = ["This", "is", "a", "test"]  # Corrected syntax error
tagged_words = nltk.pos_tag(words)
print("Tagged words:", tagged_words)


