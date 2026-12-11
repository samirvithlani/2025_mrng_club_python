name = "ROYAL TECHNOSFT"
print(name)
print(name[0])
print(name[-1])

#name[0] = "#" #TypeError: 'str' object does not support item assignment


l = len(name)
print("len = ",l)

# for i in range(0,5):
#     print(name[i],end=" ")

# for i in range(0,l):
#     print(name[i],end=" ")


# for i in range(0,len(name)):
#     print(name[i],end=" ")

# for i in range(len(name)):
#     print(i,"-",name[i])


#for each
for i in name:
    print(i,end=" ")
    