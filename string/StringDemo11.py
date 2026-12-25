data = "java is programming language"

#x = data.index("a")
#x = data.index("a",5)
#x = data.index("a",5,14)

x = data.find("a") #If ch not found it will throw -1
print(x)
y = data.find("a",x+1)
print("second a ",y)
