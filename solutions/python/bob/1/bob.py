def response(b):
    b=b.rstrip()
    if b.strip() == "":
        return "Fine. Be that way!"
    if b.isupper() and b[-1] == '?':
        return "Calm down, I know what I'm doing!"
    if b.isupper():
        return "Whoa, chill out!"
    if b[-1] == '?':
        return "Sure."
    return "Whatever."