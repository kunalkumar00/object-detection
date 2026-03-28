n=3
for i in range(1,n+1):
    for j in range(1,n*2+1):
        if(i+j-1>=n and j-i+1<=n):
            print("*",end="")
        else:
            print(" ",end="")
            print()
