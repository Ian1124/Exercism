def distance(strand_a, strand_b):
    length = len(strand_a)
    if length != len(strand_b):
        raise ValueError("Strands must be of equal length.")
    return sum(char_a != char_b for char_a,char_b in zip(strand_a,strand_b))
