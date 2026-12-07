#find LCM of 2 numbers
#10 15 -->??

no1  = 10
no2 = 15
#lcm =1
lcm =None
if no1>no2:
    lcm = no1
else:
    lcm = no2    
while True:
    #1 % 10 ==  and 1 % 15 ==0 
    #10%10 ==0 and 1=% 15 ==0
    #15%10 ==0 and 15%15 ==0
    if lcm % no1 ==0 and lcm % no2 ==0:
        break
    
    lcm+=1 #2

print("lcm = ",lcm)     