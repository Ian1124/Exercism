def distance(strand_a, strand_b):
    length = len(strand_a)
    if length != len(strand_b):
        raise ValueError("Strands must be of equal length.")
    count = 0
    for i in range(length):
        if strand_a[i] !=strand_b[i]:
            count += 1
    return count
