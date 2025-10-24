#Q1 -> String and List Manipulation
import re
from typing import List, Tuple

def analyze_sentence(sentence):
    words = sentence.split()
    total_words = len(words)
    longest_word = max(words, key=len)
    unique_words = sorted(set(words))
    return total_words, longest_word, unique_words

if __name__ == "__main__":
    sentence = "python is great and python is fun"
print(analyze_sentence(sentence))
