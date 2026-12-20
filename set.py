
# # # # Python mein Set Data Type ek collection hota hai jo multiple values store karta hai.

# # # # Set { } curly brackets se banta hai.

# # # # 1. Unordered: Items ka fixed order nahi hota.
# # # # 2. Mutable: Items add aur remove kar sakte hain.
# # # # 3. No duplicates: Same value repeat nahi hoti.
# # # # 4. No indexing: Index number se value access nahi kar sakte.

# # # # Set = Indexing nahi hoti.

# # # # Method	Kaam
# # # # add()	Value add
# # # # remove()	Value remove
# # # # # clear()	Set empty
# # # # union()	Dono sets ki values
# # # # intersection()	Common values
# # # # difference()	Different values

# # # # remove()	discard()
# # # # Item remove karta hai	Item remove karta hai
# # # # Item na mile toh error deta hai	Item na mile toh error nahi deta


# # # car = {"Toyata","Black",2026}


# # # # new_car =  {"Honda" ,"LC300"}
# # # # car.add("BMW")
# # # # car.update(new_car)
# # # # car.remove("BMW")
# # # # car.discard("BMW")
# # # # car.pop()
# # # # car.clear()
# # # # print(car)

# # # # new_car = car.copy()
# # # # print(new_car)


# # # # number = {10,90, 30,50,70,30,}

# # # # number.add(88)

# # # # print(number)

# # # # Union ka kaam: Do sets ki tamam unique values ko combine karna.
# # # # Python mein | operator Union ke liye use hota hai.

# # # # - union() = Sab unique values
# # # # - intersection() = Common values
# # # # - difference() = Different values

# # # # a = {10, 20, 30}
# # # # b = {30, 40, 50}

# # # # print(a | b)

# # # # ntersection ka matlab hai dono sets ki common values nikalna.

# # # # - intersection() = Common values
# # # # - & = Intersection operator

# # # # a = {10, 20, 30}
# # # # b = {20, 30, 40}
# # # # print(a & b)

# # # a = {1, 2, 3}
# # # b = {3, 4, 5}

# # # # print(a & b)


# # # # - operator Python Set mein difference() ke liye use hota hai.

# # # # a = {1, 2, 3}
# # # # b = {3, 4, 5}
# # # # print(a - b)


# # # # symmetric_difference()
# # # # Ye dono sets ki woh values deta hai jo common nahi hoti.
# # # # - | = Union
# # # # - & = Intersection
# # # # - - = Difference
# # # # - ^ = Symmetric Difference

# # # a = {1, 2, 3}
# # # b = {3, 4, 5}
# # # # print(a ^ b)
# # # print(a.symmetric_difference(b))


# # # a = {10, 20, 30}
# # # b = {20, 30, 40}

# # # print(b - a)

# # # x = {30,28,25}
# # # y = {30,10,90}
# # # Dono sets ki tamam unique values deta hai. Duplicate values repeat nahi hoti.
# # # print(x|y)

# # # print(x.union(y))
# # #
# # # 
# # #  Python Set mein iska kaam Intersection hai, yani dono sets ki common values nikalna.

# # #  print(x&y)

# # # Python Set mein iska naam Symmetric Difference hai.

# # # Ye dono sets ki woh values deta hai jo common nahi hoti.

# # # print(x^y)

# # # Ye check karta hai ke kya ek set ki saari values doosre set mein mojood hain.

# # # a = {12 , 00,88,77}
# # # b = {12,00,56,77}
# # # print(a.issubset(b))

# # x = {1,2,3,4}
# # y = {1,2,3,4,}
# # print(x.issuperset(y))


# # x = {1, 2, 3, 4}
# # y = {1, 2}

# # print(x.issuperset(y))


# # a = {1, 2, 3}
# # b = {4, 5, 6}

# # print(a.isdisjoint(b))


# ne by line:
# 1. num mein list store ki.
# 2. set(num) ne duplicate values remove kar di.
# 3. unique_num mein unique values store ho gayin.
# 4. print() ne result show kar diya.
# num  = [1,2,3,4,5,6,7,1,2,5,7]

# unique_num = set(num)
# print(unique_num)
x = {2,2,3,5,6,}
print(len(x))