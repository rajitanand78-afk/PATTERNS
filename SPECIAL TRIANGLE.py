r=int(input("ENTER THE VALUE FOR THE ROW: "))
p=1
print()
for o in range(r):
    for i in range(o+1):
        print(p,end=" ")
        p+=1
    print() 