import string
def is_pangram(sentence):
    alphabet = string.ascii_lowercase
    lowered = sentence.lower()
    return all(letter in lowered for letter in alphabet)
