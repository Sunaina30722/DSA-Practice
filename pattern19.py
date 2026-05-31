def pattern19(size):
    for i in range(size*2):
        if(i<size):
            for j in range(size-i):
                print("*", end=" ")
            for j in range(i*2):
                print(" ", end=" ")
            for j in range(size-i):
                print("*", end=" ")
        else:
            for j in range(i-size+1):
                print("*", end=" ")
            for j in range((size-(i-size))*2-2):
                print(" ", end=" ")
            for j in range(i-size+1):
                print("*", end=" ")
        print()
size=int(input("enter required size: "))
pattern19(size)