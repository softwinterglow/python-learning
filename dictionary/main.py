info ={
    "name":"eren",
    "languages":["javaScript","java","python"],
    "topics":("dict","set"),
    "age":20

}
print(info)



info["name"] ="yeager"

print(info.get("name"))


studetns ={
    "name":"mmikasa",
    "subjects":{
        "chemistery":80,
        "biology":90,
        "maths":96,
        "computer":49
    }
}


print(studetns.items()) #return key value pair

print(studetns.keys())
print(list(studetns.keys())) #type casting it into list


print(studetns.values())


print(studetns["subjects"]["maths"])

print(studetns.get("subjects"))

