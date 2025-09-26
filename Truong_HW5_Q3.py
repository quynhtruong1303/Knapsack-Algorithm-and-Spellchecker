#################################################
# Description: Homework 5 - Q3
#              'Toy' Spelling checker using Levenshtein
#              Edit Distance (LED) Algorithm
#              User enters text file and number of 
#              spelling suggestions to display
# Name: Nha Truong
# Due: Nov 26, 2024
#################################################

import sys
import re
from collections import Counter

# Step 1: Build dictionary from dictionary.txt
def build_dictionary(file_path):
    '''
    Reads a dictionary file and creates a frequency counter of all valid words.

    Parameters
    ----------
    file_path (str): Path to the dictionary file.

    Returns
    -------
    Counter: A Counter object with word frequencies (case-insensitive).
    '''
    with open(file_path, 'r', encoding='utf-8') as file:
        words = re.findall(r'\b[a-zA-Z]+\b', file.read().lower())
    return Counter(words)

# Step 2: Parse misspelled.txt
def parse_misspelled(file_path):
    '''
    Reads a file of misspelled text and extracts all words.

    Parameters
    ----------
    file_path (str): Path to the file containing misspelled words.

    Returns
    -------
    list: A list of words (lowercased) extracted from the file.
    '''
    with open(file_path, 'r', encoding='utf-8') as file:
        words = re.findall(r'\b[a-zA-Z]+\b', file.read().lower())
    return words

# Step 3: Levenshtein Edit Distance
def levenshtein_distance(word1, word2):
    '''
    Computes the Levenshtein edit distance between two words.

    The edit distance is the minimum number of single-character insertions, 
    deletions, or substitutions required to transform one word into the other.

    Parameters
    ----------
    word1 (str): The first word.
    word2 (str): The second word.

    Returns
    -------
    int: The Levenshtein edit distance between the two words.
    '''
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
    return dp[m][n]

# Step 4: Generate Suggestions
def generate_suggestions(misspelled_word, dictionary, max_edit_distance, min_length):
    '''
    Generates spelling suggestions for a given misspelled word.

    Parameters
    ----------
    misspelled_word (str): The word to correct.
    dictionary (Counter): A Counter object containing valid words and their frequencies.
    max_edit_distance (int): The maximum allowable edit distance for a word to be considered.
    min_length (int): The minimum word length to consider for suggestions.

    Returns
    -------
    list: A sorted list of suggestions (word, edit distance, frequency).
    '''
    suggestions = []
    for dict_word, freq in dictionary.items():
        if len(dict_word) >= min_length:
            distance = levenshtein_distance(misspelled_word, dict_word)
            if distance <= max_edit_distance:
                suggestions.append((dict_word, distance, freq))
    # Sort suggestions by (edit distance, frequency)
    suggestions.sort(key=lambda x: (x[1], -x[2]))
    return suggestions

def spelling_checker(dictionary_file, misspelled_file, max_suggestions=7, max_edit_distance=2, min_length=3):
    '''
    Performs spell checking on a list of misspelled words using a given dictionary.
    Prints suggestions for misspelled words in misspelled_file

    Parameters
    ----------
    dictionary_file (str): Path to the dictionary file.
    misspelled_file (str): Path to the file containing misspelled words.
    max_suggestions (int): The maximum number of suggestions to return for each word.
    max_edit_distance (int): The maximum allowable edit distance for suggestions.
    min_length (int): The minimum word length to consider for suggestions.
    '''
    dictionary = build_dictionary(dictionary_file)
    misspelled_words = parse_misspelled(misspelled_file)
    
    print(f"Dictionary size: {len(dictionary)}")  # Optional diagnostic print
    results = {}  # Initialize results dictionary
    count = 0

    for misspelled_word in misspelled_words:
        # Only process words not in the dictionary
        if misspelled_word not in dictionary:
            suggestions = generate_suggestions(misspelled_word, dictionary, max_edit_distance, min_length)
            print(f"Suggestions for '{misspelled_word}':", {s[0]: (s[1], s[2]) for s in suggestions[:max_suggestions]})

# Command-line interface
if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python Truong_HW5_Q3.py <max_suggestions>")
    else:
        max_suggestions = int(sys.argv[1])
        dictionary_file = "dictionary.txt"
        misspelled_file = input("Please enter the file to check for spelling: ")
        spelling_checker(dictionary_file, misspelled_file, max_suggestions)