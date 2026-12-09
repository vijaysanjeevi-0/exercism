vowels=list('aeiou')
def translate(words):
    word=words.split(" ")
    op=[]
    
    for text in word:
        op.append(convert(text))
    result = " ".join(op)
    return result

def convert(text):
    if (text[0] in vowels) or (text[0:2] in ['xr','yt']):
        text = rule1(text)
    elif 'qu' in text:
        text = rule3(text)
    elif 'y' in text and text[0] != 'y' :
        text = rule4(text)
    else:
        text = rule2(text)
    text += 'ay'
    return text
    
        
    
def rule1(text):
    if (text[0] in vowels) or (text[0:2] in ['xr','yt']):
        return text
    return text
def rule2(text):
    if text[0] not in vowels:
        listindex = [text.find(i) for i in vowels if i in text]
        minindex = min(listindex, default=0)
        text = text[minindex:]+text[:minindex]
        return text
    return text
def rule3(text):
    if 'qu' in text:
        inde = text.find('qu')
        if any([v in text[:inde] for v in vowels]):
            return rule2(text)
        else:
            index = inde + 2 
            text = text[index:]+text[:index]
        return text
    return text
def rule4(text):
    if 'y' in text:
        index = text.find('y')
        if any([v in text[:index] for v in vowels]):
            return rule2(text)
        else:
            text = text[index:]+text[:index]
            return text
    return text