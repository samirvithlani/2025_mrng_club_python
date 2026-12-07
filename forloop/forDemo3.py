#take 1 no from user and factorial of it
#5 -> 120 [5*4*3*2*1]

no = int(input("enter no :"))
fact =1
for i in range(1,no+1):
    fact*=i

print(fact)    
    