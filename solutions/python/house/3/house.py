def recite(start_verse, end_verse):
    VERSE = (('the house', 'that Jack built'),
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
            ('the horse and the hound and the horn', 'that belonged to'))

    result = []
    for verse_idx in range(start_verse-1, end_verse):
        part = ['This is']
        for i in range(verse_idx, -1, -1):
            who, action = VERSE[i]
            part.append(who)
            part.append(action)
        result.append(' '.join(part)+'.')
    return result

