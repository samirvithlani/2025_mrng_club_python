#A = 65 a = 97

print(ord('A'))
print(chr(98))

#convert string to upper case without using upper function

name ="arOyal"
#hint ord char (+)
upperName = ""

for i in name:
    #print(ord(i)-32)
    #print(chr(ord(i)-32))
    if ord(i)>=97 and ord(i)<=122:
        upperName+=chr(ord(i)-32)
    else:
        upperName+=i
            

print(upperName)    
    
    