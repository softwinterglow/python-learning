# functions are block of reusable code


# def happy_birthday(name):
#     print(f"happy birthday {name}")
#     print(f"happy birthday day to you")

# happy_birthday("eren")  
# happy_birthday("mikasa")    


## program to display user birthyear assuming its year 2026
# def birthYear():
#     userAge = int(input("enter your age"))
#     print(f"you were born in year ", 2026-userAge)

# birthYear()


## basic arithmetic operations program

def add(a,b):
    c = a+b
    return c

def subtract(a,b):
    c= a-b
    return c


def multiply(a,b):
    c = a*b
    return c

def divide(a,b):
    if b==0:
        print("number is not divisible by 0")
    else:
        c = a/b
        return c


print(add(10,20))
print(subtract(30,10))
print(multiply(2,2))
print(divide(10,2))

