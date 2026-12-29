def recite(start_verse, end_verse):
    VERSE = [('the house', 'that Jack built'),
            ('the malt', 'that lay in'),
            ('the rat','that ate'),
            ('the cat', 'that killed'),
            ('the dog', 'that worried'),
            ('the cow with the crumpled horn', 'that tossed'),
            ('the maiden all forlorn', 'that milked'),
            ('the man all tattered and torn', 'that kissed'),
            ('the priest all shaven and shorn', 'that married'),
            ('the rooster that crowed in the morn', 'that woke'),
            ('the farmer sowing his corn', 'that kept'),
            ('the horse and the hound and the horn', 'that belonged to')]
    start = start_verse - 1
    end = end_verse
    result = []
    for i in range(start, end):
        part = []
        for j in range(0, i + 1):
            part.append(VERSE[j][1])
            part.append(VERSE[j][0])
        part.reverse()
        result.append('This is '+' '.join(part)+'.')
    return result

