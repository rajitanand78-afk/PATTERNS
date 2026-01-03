r=int(input('ENTER THE VALUE OF THE ROW: '))
p=str(input("ENTER A EMOJI FOR THE PATTERN: "))
print()
for o in range(r):
    for i in range(o+1):
        print(p,end=" ")
    print()    
