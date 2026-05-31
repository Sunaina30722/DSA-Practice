def pattern18(size):
    for i in range(size):
        for j in range(65+size-i-1,65+size):
            print(chr(j), end=" ")
        print()
size=int(input("enter the size: "))
pattern18(size)