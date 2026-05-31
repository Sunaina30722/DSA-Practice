def pattern20(size):
    for i in range(size*2-1):
        if(i<size):
            for j in range(i+1):
                print("*", end=" ")
            for j in range((size-(i+1))*2):
                print(" ", end=" ")
            for j in range(i+1):
                print("*", end=" ")
        else:
            for j in range((size)-(i-size+1)):
                print("*", end=" ")
            for j in range((i-size+1)*2):
                print(" ", end=" ")
            for j in range((size)-(i-size+1)):
                print("*", end=" ")
        print()
size=int(input("enter the required size: "))
pattern20(size)