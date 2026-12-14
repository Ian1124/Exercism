def convert(number):
    sounds = (3, 'Pling'),(5, 'Plang'),(7, 'Plong')
    output = ''.join(sound for factor, sound in sounds if not number % factor)
    return output or str(number)
