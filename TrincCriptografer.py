def trincConvert(_text):
    textList = list(_text)
    finalText = [ ]
    result = [ ]
    finalAdd = False
    countmax = ((len(textList)) // 3)
    if len(textList) % 3 != 0:
        finalAdd = True
    count = 0
    while  count < countmax:
        _count = count * 3
        finalText.append([textList[_count],textList[_count + 1],textList[_count + 2]])
        count += 1
    if finalAdd == True:
        if len(textList) % 3 == 1:
            finalText.append([textList[len(textList) - 1]])
        else:
            finalText.append([textList[len(textList) - 2], textList[len(textList) - 1]])
    for trinc in finalText:
        if len(trinc) == 3:
            last = trinc.pop(2)
            middle = trinc.pop(1)
            first = trinc.pop(0)
            trinc.append(middle)
            trinc.append(last)
            trinc.append(first)
    count = 0
    result = finalText[::-1]
    for _list in result:
        result[count] = "".join(_list)
        count += 1
    return "".join(result)
def trincUnconvert(_text):
    textList = list(_text)
    inverted = textList[::-1]
    finalAdd = False
    finalText = [ ]
    result = [ ]
    count = 0
    countmax = len(inverted)//3
    if len(inverted) % 3 != 0:
        finalAdd = True
    while count < countmax:
        _count = count*3
        finalText.append([inverted[_count],inverted[_count + 1], inverted[_count + 2]])
        count += 1
    if finalAdd == True:
        if (len(inverted) % 3) == 1:
            finalText.append([inverted[- 1]])
        else:
            finalText.append([inverted[- 2], inverted[- 1]])
    for trinc in finalText:
        if len(trinc) == 3:
            trinc = [trinc[1], trinc[2], trinc[0]]
            middle = trinc.pop(2)
            last = trinc.pop(1)
            first = trinc.pop(0)
            trinc.append(first)
            trinc.append(middle)
            trinc.append(last)
    for string in finalText:
        result.append("".join(string))
    return "".join(result)

phrase = input("Digite sua mensagem\n")
print(trincConvert(phrase))
rePhrase = input("Coloque uma frase criptografada\n")
print(trincUnconvert(rePhrase))
