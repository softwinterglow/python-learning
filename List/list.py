marks = [12,32,424,1231,1313,"Apple"]
marks.append(1532)
# marks.sort(reverse=True)
print(marks)

# wap to check if lists contains palindrome or not  

list1 = [1,2,1]
list2 = [1,2,3]

copyList1 = list1.copy()
copyList1.reverse()
if(list1 == copyList1):
    print("palindrome")
else:
    print("not palindrome")


# ----- List 2 -----
if list2 == list2[::-1]:
    print("List2 is palindrome")
else:
    print("List2 is not palindrome")



        