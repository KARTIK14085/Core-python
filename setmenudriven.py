S=set()
while True:
    print("\n 1.create 2.append 3.delete 4.sort 5.length 6.exit")

    ch=int(input("enter number"))

    if ch==1:
        S=set(map(int,input("enter the set")))
        print("set",S)

    elif ch==2:
        value=int(input("enter to append"))
        S.add(value)
        print("set",S)6

    elif ch==3:
            S.clear()
            print("set deleted")

    elif ch==4:
                
                S.sort()
                print("list",S)
                

    elif ch == 5:
        print("Length:", len(S))

    elif ch==6:
          break

