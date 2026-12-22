def rotate(text, key):
    shifted = []
    for char in text:
        if 'a' <= char <= 'z':
            shifted.append(chr((ord(char) - ord('a') + key) % 26 + ord('a')))
        elif 'A' <= char <= 'Z':
            shifted.append(chr((ord(char) - ord('A') + key) % 26 + ord('A')))
        else: shifted.append(char)
    return ''.join(shifted)
