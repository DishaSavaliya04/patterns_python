a=15
n=6
for i in range(1,a+1):
    for j in range(1,a+1):

        if i==a or i==1 or j==a or j==1 or i==8 and j==8:
            print("0",end=" ") 

        elif i<n+2 and j<n+2 and j>=i:
               print(n-j+2,end=" ")

        elif i<n+2 and j>n+2 and j>=a-i+1 :
            print(a-j, end=" ")

        elif i>n+2 and j<n+2 and j<=a-i+1:
               print(j-1,end=" ") 

        elif i>n+2 and j>n+2 and j<=i: 
             print(j-8,end=" ") 

        else:
            print("  ",end="")
    print()
print()



    
        
