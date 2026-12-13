def is_isogram(phrase):
    if phrase == '':
        return True
    phrase = phrase.replace('-',' ')
    phrase = phrase.lower().replace(' ','')
    counts = {}
    for i in phrase:
        counts[i] = counts.get(i, 0) + 1
    if max(counts.values()) < 2:
        return True
    return False