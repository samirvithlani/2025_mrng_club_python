#get starting point and ending point from user and print in loop
#1 10 --> 1 ,2,3,4,5,6,...
#sp = 10 ep -1

sp = int(input("enter sp :"))
ep = int(input("enter ep :"))

stepper = None
if sp>ep:
    stepper = -1
    ep-=1
else:
    stepper = 1    
    ep+=1

for i in range(sp,ep,stepper):
    print(i,end=" ")

# if sp <ep:
#     for i in range(sp,ep+1):
#         print(i)
# else:
#     for i in range(sp,ep-1,-1):
#             print(i)
            
    