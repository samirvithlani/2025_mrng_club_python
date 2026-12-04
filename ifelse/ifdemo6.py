#and or not
'''
    cond1 and cond2
    T---->T ---->T
    F----------->F
    T----->F---->F
    
    cond1 or cond2
    
    T------------>T
    F ----->T ---->T
    F------>F----->F

'''

aadharcard = True
checkintime = 10

if aadharcard and checkintime==11:
    print("invalid checkin")    
else:
    print("valid..")    
    


