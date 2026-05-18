#lets print 1 to 10, 3 times


# for x in range(3):
#     for y in range(1,10):
#         print(y, end="") #end =By default, print() adds a newline (\n) at the end. with end "" it prints in the same line instead of moving to next
#     print()    



#program to print rows and column from user

rows = int(input("enter number of rows"))
column = int(input("enter number of column"))
symbol = input("enter symbol to use")

for i in range(rows):
    for j in range(column):
        print(symbol, end="")
    print()    
          