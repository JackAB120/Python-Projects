shift = int(input("Shift: "))
text = input("Message: ")
ceasar_encode = text
for ch in ceasar_encode:
    new = ord(ch) + shift
    print(chr(new),end='')