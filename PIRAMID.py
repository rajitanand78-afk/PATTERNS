r=int(input('ENTER THE VALUE FOR THE ROW: '))
space=r-1
for i in range(1,r+1):
    for s in range(space):
      print(end=" ")
    space-=1

    for d in range(2*i-1):
       print(end='*')
    print() 