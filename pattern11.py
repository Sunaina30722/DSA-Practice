def pattern11(size):
    for i in range(size):
        digit=1
        if(i%2==0):
            for j in range(i+1):
                print(digit, end=" ")
                digit=1-digit
        else:
            for j in range(i+1):
                digit=1-digit
                print(digit, end=" ")
        print()
size=int(input("enter the size: "))  
pattern11(size)