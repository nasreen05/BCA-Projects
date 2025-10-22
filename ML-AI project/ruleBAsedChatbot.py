import re
import random

class RuleBot:
    # Potential negative responses
    negative_responses = {"no", "never", "nope", "nah", "not a chance", "sorry", "naw", "maybe later.", "I’m not sure"}
    
    # Potential exit commands
    exit_commands = {"goodbye", "quit", "pause", "exit", "bye", "later"}
    
    # Random starter questions
    random_starter_questions = (
        "Hi there! How can I assist you with our services today?",
        "Are you looking for details about a specific product or service?",
        "Do you need help tracking your order?",
        "Can I suggest some of our top-rated products for you?",
        "Are you experiencing any issues with our product or service?",
        "Do you need help logging into your account or managing your profile?",
        "Would you like to know about our current deals and discounts?",
        "How has your experience been with our service so far?",
        "Welcome! Would you like a quick tour of what we offer?",
        "Are you looking to return or exchange a product?",
        "Do you want to learn more about our subscription plans?",
        "Can I help you with payment options or issues?",
        "Are you looking for information about shipping and delivery times?",
        "Would you like help customizing your product or service?",
        "Can you tell me a bit about your needs so I can assist you better?"
    )

    def __init__(self):
        # Define intents and associated regex patterns
        self.intents = {
            'describe_planet_intent': r'.*\s*your planet.*',
            'answer_why_intent': r'.*why\sare.*',
            'about_you_intent': r'.*\s*you'
        }

    def greet(self):
        """Initiate a greeting and start the chat if user agrees."""
        self.name = input("What is your name?\n")
        will_help = input(f"Hi {self.name}, I am a Rule-Bot. Will you help me learn about your planet?\n").lower()
        if will_help in self.negative_responses:
            print(f"Okay {self.name}, have a nice Earth day!")
        else:
            self.chat()

    def make_exit(self, reply):
        """Check if the user's reply contains an exit command."""
        return reply.lower() in self.exit_commands

    def chat(self):
        """Start a chat session with the user."""
        reply = input(random.choice(self.random_starter_questions).lower())
        while not self.make_exit(reply):
            reply = input(self.match_reply(reply))
        print(f"Goodbye {self.name}! Feel free to chat again anytime.")

    def match_reply(self, reply):
        """Match the user's reply to an intent and return the corresponding response."""
        for intent, pattern in self.intents.items():
            if re.match(pattern, reply):
                return getattr(self, intent)()
        return self.no_match_found()

    def describe_planet_intent(self):
        """Handle 'describe planet' intent."""
        responses = [
            "My planet is a utopia of diverse organisms and species.",
            "I am from Opidius, the capital of the Wayward Galaxies."
        ]
        return random.choice(responses)

    def answer_why_intent(self):
        """Handle 'answer why' intent."""
        responses = [
            "I come in peace.",
            "I am here to collect data on your planet and its inhabitants.",
            "I heard the coffee here is good!"
        ]
        return random.choice(responses)

    def about_you_intent(self):
        """Handle 'about you' intent."""
        return "I am a Rule-Based chatbot designed to assist customers and solve their problems."

    def no_match_found(self):
        """Handle unmatched user input."""
        responses = [
            "Please tell me more.",
            "Tell me more!",
            "Why do you say that?",
            "I see. Can you elaborate?",
            "Interesting. Can you tell me more?",
            "I see. How do you think?",
            "Why?",
            "How do you think I feel when you say that?"
        ]
        return random.choice(responses)

# Run the chatbot
AlienBot = RuleBot()
AlienBot.greet()
