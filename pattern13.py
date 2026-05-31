def pattern13(size):
    digit=1
    for i in range(size):
        for j in range(i+1):
            print(digit, end=" ")
            digit+=1
        print()
size=int(input("enter required size: "))
pattern13(size)