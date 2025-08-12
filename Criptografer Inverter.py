letters = []
def convert(_text,_position = 0, _count = 0):
    length = len(_text) - 1
    while length >= _count:
        try:
            letters[_count] = chr(int(ord(_text[length - _count])) + _position)
        except:
            letters.append(chr(int(ord(_text[length - _count])) + _position))
        finally:
            _count += 1
print("Coloque sua mensagem")
text = list(input())
print("Escolha sua criptografagem")
position = int(input())
convert(text,position)
print("Sua mensagem fica assim:")
print("".join(letters))