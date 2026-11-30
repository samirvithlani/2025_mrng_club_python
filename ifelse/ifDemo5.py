citizen = False
aadahar = True # mendetory
pancard = True
NRI = True

if citizen==True:
    print("you are eligible..")
    if aadahar:
        print("you are eleigible for step 2 via aadhar")
    elif pancard:
        print("you are eligible for step 2 via pan card")    
    else:
        print("exit..")    
elif NRI == True:
    print("you will have passport using NRI ...")
            
else:
    print("first reborn here !!")        
        
