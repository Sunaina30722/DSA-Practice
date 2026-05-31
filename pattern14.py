def pattern14(size):
    for i in range(size):
        for j in range(65,65+i+1):
            print(chr(j), end=" ")
        print()
size=int(input("enter the size: "))
pattern14(size)