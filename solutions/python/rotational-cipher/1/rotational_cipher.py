def rotate(text, key):
    c = ''
    if key > 25 :
        key%=26
    for i in text:
        if 'a' <= i <= 'z':
            c+=chr((ord(i) - ord('a') + key) % 26 + ord('a'))
        elif 'A' <= i <= 'Z':
            c+=chr((ord(i) - ord('A') + key) % 26 + ord('A'))
        else:
            c+=i
    return c