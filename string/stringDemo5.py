fname = "virat"
lname = "kohli"

fullname = fname +" "+  lname

print(fullname)
#fullname[0]="x" #new 

data1 = "java"
revData = ""

# for i in data1:
#     revData = revData + i

for i in range(len(data1)-1,-1,-1):
    revData = revData + data1[i]

print(revData)    