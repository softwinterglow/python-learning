# numbers = [1,2,3,4,5]

# for nums in reversed(numbers):
#     print(nums, end="-")


# print()

# fruits = ("kiwi","mango","banana","apple")
# for fruit in fruits:
#     print(fruit, end=", ")    


# # for dictionary

my_dictionary ={
    "A":1, "B":2, "C":3
}

#to print keys only
for keyy in my_dictionary.keys():
    print("key ",keyy)


#to print values only
for values in my_dictionary.values(): 
    print("values ",values)   

## to print both key and values
for key,value in my_dictionary.items():
    print("keys and values ",key, value)