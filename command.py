from __future__ import annotations
import datetime
import webbrowser
import random
import math

import wikipedia
import pyjokes

# Public entry point 
def handle_command(query: str) -> str:

    q = query.lower()

    # ── Greetings
    if _matches(q, ["hello", "hi", "hey"]):
        return _greeting()
    
    if _matches(q,["how are you", "how r you", "you doing"]):
        return "I'm doing great, thanks for asking! How can I help you today?"
    
    if _matches(q, ["what is your name", "who are you", "your name"]):
        return "I'm Arial, your personal voice assistant!"
    
    # ── Time & Date
    if _matches(q, ["time", "what time"]):
        return _current_time()
    
    if _matches(q, ["date", "today's date", "what date"]):
        return _current_date()
    if _matches(q, ["day", "what day"]):
        return _current_day()
    
    # ── Wikipedia search
    if _matches(q, ["who is", "what is", "tell me about", "search for",
                    "wikipedia", "define", "explain"]):
        return _wikipedia_search(q)
    
    # ── Open websites
    if _matches(q, ["open youtube"]):
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube for you!"
    
    if _matches(q, ["open google"]):
        webbrowser.open("https://www.google.com")
        return "Opening Google!"
    
    if _matches(q, ["open github"]):
        webbrowser.open("https://www.github.com")
        return "Opening GitHub!"
    
    # ── Calculator
    if _matches(q, ["calculate", "compute", "math", "plus", "minus",
                    "multiply", "divide", "square root", "power"]):
        return _calculate(q)
    
    #  ── Jokes 
    if _matches(q, ["joke", "funny", "make me laugh", "tell me a joke"]):
        return pyjokes.get_joke()
    
    # ── Trivia
    if _matches(q, ["trivia", "fun fact", "did you know", "fact"]):
        return _fun_fact()
    
    # ── Thank you
    if _matches(q, ["thank you", "thanks", "thank u"]):
        return "You're welcome! Always happy to help."
    
    # ── Fallback
    return("I'm not sure how to help with that yet. "
            "Try asking me the time, date, a fun fact, a joke, or to search something.")


#----------
# Helpers
#----------

def _matches(query: str, keywords: list[str]) -> bool:
    return any(kw in query for kw in keywords)

def _greeting() -> str:
    options = [
        "Hello! Great to hear from you. What can I do for you?",
        "Hey there! How can I assist you today?",
        "Hi! I'm here and ready to help.",
    ]
    return random.choice(options)

def _current_time() -> str:
    now = datetime.datetime.now().strftime("%I:%M %p")
    return f"The current time is {now}"

def _current_date() -> str:
    today = datetime.datetime.now().strftime("%B %d, %Y")
    return f"Today's date is {today}."

def _current_day() -> str:
    day = datetime.datetime.now().strftime("%A")
    return f"Today is {day}."

def _wikipedia_search(query: str) -> str:
    # Strip common filler words so Wikipedia gets a clean topic
    for filler in ["who is", "what is", "tell me about", "search for",
                   "wikipedia", "define", "explain", "please"]:
        query = query.replace(filler, "").strip()
    
    if not query:
        return "What would you like me to look up?"
    
    try:
        summary = wikipedia.summary(query,sentences=2,auto_suggest = True)
        return summary
    except wikipedia.DisambiguationError as e:
        return f"That topic is ambiguous. Did you mean: {', '.join(e.options[:3])}?"
    except wikipedia.PageError:
        return f"I couldn't find a Wikipedia page for '{query}'. Try rephrasing."
    except Exception:
        return "Sorry, I ran into a problem searching Wikipedia."
    

def _web_search(query: str) -> str:
    for filler in ["search", "google", "look up", "find", "please", "for"]:
        query = query.replace(filler, "").strip()
 
    if not query:
        return "What would you like me to search?"
 
    url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
    webbrowser.open(url)
    return f"Searching Google for '{query}' and opening the results in your browser."

def _calculate(query: str) -> str:
    """Very simple text-based math evaluator."""
    try:
        # Square root shortcut
        if "square root" in query:
            num = float("".join(c for c in query if c.isdigit() or c == "."))
            return f"The square root of {num:.0f} is {math.sqrt(num):.4f}."
 
        # Replace spoken words with operators
        expr = (query
                .replace("plus", "+")
                .replace("minus", "-")
                .replace("multiplied by", "*")
                .replace("times", "*")
                .replace("multiply", "*")
                .replace("divided by", "/")
                .replace("divide", "/")
                .replace("power", "**")
                .replace("to the", "**")
                .replace("calculate", "")
                .replace("compute", "")
                .replace("math", "")
                .strip())
        # Keep only safe characters
        safe_expr = "".join(c for c in expr if c in "0123456789.+-*/() **")
        result = eval(safe_expr)
        return f"The answer is {result}" 
    except Exception:
        return "I had trouble calculating that. Please try rephrasing, e.g. 'calculate 5 plus 3'."
    

_FACTS = [
    "Honey never spoils — archaeologists have found 3,000-year-old honey in Egyptian tombs.",
    "A day on Venus is longer than a year on Venus.",
    "Octopuses have three hearts and blue blood.",
    "Bananas are berries, but strawberries are not.",
    "The Eiffel Tower can grow about 15 cm taller during summer due to thermal expansion.",
    "A group of flamingos is called a flamboyance.",
    "Water can boil and freeze at the same time — this is called the triple point.",
    "The human brain uses about 20% of the body's total energy.",
]
 
def _fun_fact() -> str:
    return "Here's a fun fact: " + random.choice(_FACTS)
 

