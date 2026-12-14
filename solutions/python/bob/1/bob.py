def response(hey_bob):
    cleaned = hey_bob.strip()
    if not cleaned:
        return 'Fine. Be that way!'
    if cleaned.isupper() and hey_bob[-1]=='?':
        return "Calm down, I know what I'm doing!"
    if cleaned[-1]=='?':
        return 'Sure.'
    if cleaned.isupper():
        return 'Whoa, chill out!'
    return 'Whatever.'
    