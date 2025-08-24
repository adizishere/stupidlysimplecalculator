a = int(input("Enter Number Here : "))
b = int(input("Enter Second Number Here : "))
c = int(input("Enter function here. (+ = 1, - = 2, * = 3, and / = 4) : "))

if c==1:
    print(a+b)
elif c==2:
    print(a-b)
elif c==3:
    print(a*b)
elif c==4:
    print(a/b)
else:
    print("Error, One of your values was not comprehended by our system.")
