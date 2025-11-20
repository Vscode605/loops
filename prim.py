n=int(input("enter a number : "))
flag= False
if n >1:
    for i in range (2,n):
        if (n %i )==0:
            flag=True
            break
        
if flag:
    print(n," is not a prim number.")
else:
    print(n," is a prim number.")