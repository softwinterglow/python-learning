## to print fibonacci number

# def fibNum(num):
#     if num ==0:
#         return 0
#     elif num == 1:
#         return 1
#     else:
#         return fibNum(num-1)+ fibNum(num-2)
    
# print(fibNum(10))



## to print n number to 1 using recursion

# def show(n):
#     if n==0:
#         return
#     else:
#         print(n)
#         show(n-1)

# show(10)      


## to print factorial number

def fact(n):
    if n==0 or n==1:
        return 1
    else:
        return n*fact(n-1)
    
print(fact(4))    