#fibbonaci series:
#0 1 1 2 3 5 8 13 ..
a = 0
b = 1
sum=0

print(f"{a} {b}",end=" ")
#0 1
for i in range(1,10):
    #sum  0 + 1
    #sum  1 + 1
    sum = a + b
    print(sum,end=" ") #1 2
    #a = 1
    a = b
    #b = 1
    b = sum
    
