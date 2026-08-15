L=[]
while True:
    print("\n 1.create 2.append 3.delete 4.sort 5.length 6.exit")

    ch=int(input("enter number"))

    if ch==1:
        L=list(map(int,input("enter the list")))
        print("list",L)

    elif ch==2:
        value=int(input("enter to append"))
        L=value.append()
        print("list",L)

    elif ch==3:
            L.clear()
            print("list deleted")

    elif ch==4:
                
                L.sort()
                print("list",L)

    elif ch == 5:
        print("Length:", len(L))

    elif ch==6:
          break

