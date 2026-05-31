def pattern12(size):
    for i in range(size): 
        for j in range(1,i+2): 
            print(j, end=" ") 
        for j in range(((size-i)*2)-2): 
            print(" ", end=" ") 
        for j in range(i+1,0,-1): 
            print(j, end=" ") 
        print() 
size=int(input("Enter the required size: ")) 
pattern12(size)