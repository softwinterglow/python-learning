# set is a collection data type that store multiple item which contains only unique values and not duplicates
#

set1 ={1,2,3,4,5,6}
print(set1)
# set1.remove(2)
set1.discard(2)
print(set1)



set2 = {1,1,3,3,4,5,2}
print(set2)


collection = set() #to declare set
print(type(collection))


s1 = {1,2,3}
s2 = {2,3,4}
print(s1.union(s2)) #combines both set values and return new
print(s1.intersection(s2)) #combines common values and return new


#practice question 
#question from apna collage yt 

#store the following word in the python dictionary

dictionary={
   "cat":"a small sily animal",
    "table":["a piece of furniture","list of fact and figures"]
}
print(dictionary)


#You are given a list of subjects for students, Assume one classroom is require for 1 subject.
#  How many classroms are needed by all students
#"python","java","c++","python", javascript",
#"java", "python","java","c++","c"

subjectsList = {"python","java","c++","python", "javascript","java", "python","java","c++","c"}
print("class room needed by all students are : ",len(subjectsList))
