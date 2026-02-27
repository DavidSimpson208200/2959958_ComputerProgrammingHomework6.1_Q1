def root(a,b,c):
    d = b**2 - 4*a*c
    if d < 0:
        print("No real root")
    elif d > 0:
        x1 = (-b + ((d)**0.5))/(2*a)
        x2 = (-b - ((d)**0.5))/(2*a)
        print(f"There are two roots : {x1,x2}")
    else:
        x3 = (-b)/(2*a)
        print(f"There is only one root : {x3}")
a = float(input("Enter the value of a: "))
b = float(input("Enter the value of b: "))
c = float(input("Enter the value of c: "))
root(a,b,c)