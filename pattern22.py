def pattern22(size):
    for i in range(size*2-1):
        for j in range(size*2-1):
            left= j
            top= i
            right= (size*2-2)-j
            down= (size*2-2)-i
            print(size-min(min(left, right), min(top, down)), end=" ")
        print()
size=int(input("enter size: "))
pattern22(size)