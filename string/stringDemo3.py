#take a name form user and check how mnay vovels are there

name = "india"
count=0
# for i in name:
#     if i =="a" or i =="e" or i =="o" or i =="u" or i=="i":
#         count+=1

# 
for i in name:
    if i not in "aeiou":
        count+=1

# for i in name:
#     if i in "a" or i in "e" or i in "i":
#         count+=1
print(count)        


#india is my country
