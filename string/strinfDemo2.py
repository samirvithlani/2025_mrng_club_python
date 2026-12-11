name = "royal"

#if o is presnet element is present
flag = False
index = -1
for i in range(len(name)):
    if name[i] =='z':
        index = i
        flag = True
        break

# print(flag)    
print(index)    

if "o" in name:
    print("present")