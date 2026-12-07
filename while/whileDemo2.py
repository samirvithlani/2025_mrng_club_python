#123 ->3
count =0
no = 123

# 123!=0 
while no!=0:
    #no = 123/10 12
    #12 = 12/10 = 2
    #1 = 1/10 = 0
    no = no // 10
    print(no)
    count+=1 #1 2 3

print("count = ",count)    