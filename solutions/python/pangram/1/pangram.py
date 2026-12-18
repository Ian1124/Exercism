import string
def is_pangram(sentence):
    all_letter = string.ascii_lowercase
    sentence = sentence.lower()
    for char in sentence:
        all_letter = all_letter.replace(char, '')
    if all_letter == '':
        return True
    return False
