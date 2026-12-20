# # # # # # Python Dictionary Methods
# # # # # # Method	Kaam
# # # # # # get()	Key ki value lena
# # # # # # keys()	Saari keys lena
# # # # # # values()	Saari values lena
# # # # # # items()	Key aur value dono lena
# # # # # # update()	Dictionary update karna
# # # # # # pop()	Specific item delete karna
# # # # # # popitem()	Last inserted item delete karna
# # # # # # clear()	Dictionary empty karna
# # # # # # copy()	Dictionary ki copy banana
# # # # # # setdefault()	Key missing ho toh add karna



# # # # # student = {
# # # # #     "name": "Rehman",
# # # # #     "age": 18,
# # # # #     # "city": "Hyderabad",
# # # # #     # "gender":"Male",
# # # # #     # "marks": 90.9,
# # # # #     # "passed": True,
# # # # #     # "skills": ["python","java","c++"]
# # # # # }

# # # # # # for  key, value in student.items():
# # # # #     # print(key, " : " ,value)
# # # # # # print(len(student))
# # # # # # print(student.get("name"))
# # # # # # print(student.keys())  # This will print all keys in the dictionary
# # # # # # print(student.values())  # This will print all values in the dictionary
# # # # # # print(student.items())
# # # # # # print(student.popitem())

# # # # # # updata  abhi karta hain  add abhi karta hain 

# # # # # # student.update({"city": "karachi"})

# # # # # # print(student.pop("age"))
# # # # # student.popitem()

# # # # # # print(student.clear())
# # # # # print(student)

# # # # # new_student = student.copy()
# # # # # print(new_student)


# # # # # # # student["class"] = "12th"

 
# # # # # # # print(student)
# # # # # # # print(student["city"])
# # # # # # # print(type(student))


# # # # # # # Nested Dictionary 

# # # # # # students = {
# # # # # #     "student1": {
# # # # # #         "name": "Rehman",
# # # # # #         "age": 18
# # # # # #     },
# # # # # #     "student2": {
# # # # # #         "name": "Ali",
# # # # # #         "age": 20
# # # # # #     }
# # # # # # }

# # # # # # print(students)



# # # # # # get() Method
# # # # # # What: get() kisi key ki value return karta hai.

# # # # # # student = {
# # # # # #     "name": "Rehman",
# # # # # #     "age": 18,
# # # # # #     "city": "Hyderabad"
# # # # # # }

# # # # # # print(student.get("name"))


# # # # student = {"name": "Rehman"}

# # # # student.setdefault("name", "Ali")

# # # # print(student)


# # # student = {
# # #     "name": "Rehman",
# # #     "age": 18
# # # }

# # # student["city"] = "Hyderabad"

# # # # print(student)

# # # test = str(student)
# # # print(test)
# # # print(type(test))

# # age = 18
# # name = "Rehman"

# # result = name + str(age)

# # print(result)


# car = {
#     "color" : "black",
#     "model" : "2026",
#     "price" : 70000000,
#     "hp" : 700

# }


print(car.get("color"))
print(len(car))
print(car.values())
print(car.keys())
print(list(car.keys()))
print(list(car.values()))
print(car.items())
print(car.popitem())
print(car.pop("hp"))
print(car.update({"hp": 600}))
print(car.setdefault("hp", 600))
print(car.clear())
print(car.copy())
print(car.setdefault("hp", 600))



print(car)