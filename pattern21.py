def pattern21(size):
    for i in range(size):
        if(i==0 or i==size-1):
            for j in range(size):
                print("*", end=" ")
        else:
            print("*", end=" ")
            for j in range(size-2):
                print(" ", end=" ")
            print("*", end=" ")
        print()
size=int(input("enter the size: "))
pattern21(size)