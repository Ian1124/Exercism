def convert(number):
    SOUNDS = (3, 'Pling'),(5, 'Plang'),(7, 'Plong')
    output = ''.join(sound for factor, sound in SOUNDS if not number % factor)
    return output or str(number)
