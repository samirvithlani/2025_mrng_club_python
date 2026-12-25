name = "PYTHON"
print(name[0])
print(name[1])
print(name[5])

print(name[-1])
print(name[-2])
print(name[-6])


#string[start:stop:step]

print(name[0:3]) #PYT
print(name[1:4]) #YTH

#ommiting starting index
print(name[:3]) #PYT
print(name[:4]) #PYT
print(name[:5]) #PYT

#ommiting ending index
print(name[1:]) #YTHON
print(name[3:]) #YTHON

#ommiting both index
print(name[:])

#stepes
text ="PYTHONPROGRAMMING"
print(text[::1])
print(text[::2])
print(text[1::2])

#neg sllicing:
print(text[-3:])
print(text[-4:])
print(text[:-2])
print(text[-5:-1])

#string reverse:
print(text[::-1])