def is_pangram(sentence):
    l = set("abcdefghijklmnopqrstuvwxyz")
    s = set(sentence.lower())
    return l.issubset(s)
