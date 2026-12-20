# # # Operator	Kaam
# # # is	Check karta hai ke dono same object hain.
# # # is not	Check karta hai ke dono alag objects hain.

# # - == values compare karta hai.
# # - is object ki identity check karta hai.

# # is Returns True if both variable point to the same object
# not Returns True if both variable point to different object

x = [10,20,30]
y = [10,20,30]
print(x is y)

x = 1000
y = 1000
print(x is y)


a = "python"
b = "python"
print(a is b)
print(a is not  b)

R = [10,20,30]
F = [20,20,30]
print(R is not F)
