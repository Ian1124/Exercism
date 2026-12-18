vowels = ('a', 'e', 'i', 'o', 'u')
def _translate_word(text):
    if text.startswith(vowels + ('xr', 'yt')):
        return f"{text}ay"
    for index, char in enumerate(text):
        if char in vowels:
            if char == 'u' and index > 0 and text[index - 1] == 'q':
                continue
            return f"{text[index:]}{text[:index]}ay"
        if char == 'y' and index > 0:
            return f'{text[index:]}{text[:index]}ay'
    return f"{text}ay"
def translate(text):
    return ' '.join(_translate_word(word) for word in text.split())