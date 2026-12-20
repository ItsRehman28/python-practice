# # Ye Python ke Bitwise Operators hain. Ye numbers ko un ke bits (0 aur 1) par kaam karte hain.

# # Misal ke liye a = 5 aur b = 3 lete hain:

# # 5 binary mein 0101 hai
# # 3 binary mein 0011 hai



# # # # AND operator hain 



# # # a  = 5
# # # b = 4
# # # print(bin(a&b))
# # # print(a&b)

# # # # OR operator hain


# # # x = 6
# # # y = 7
# # # print(bin(x|y))
# # # print(x|y)


# # # # XOR operator hain

# # # x = 3
# # # y = 8
# # # print(bin(x^y))
# # # print(x^y)

# # # # NOT operator hain

# # # a = 7

# # # print(bin(~a))
# # # print(~a)
# # # # ~x  = -(x+1


# # # # left shift operator hain 

# # # a = 5 
# # # print(a << 2)


# # # a = 7
# # # print(a << 3)


# # # x = 2
# # # print(x << 2)



# # # # Right shift operator hain 
# # # a = 5
# # # print(a >> 2)

# # # a = 7
# # # print(a >> 2)

# # # x = 4
# # # print(x >> 2)



# # # a = 9
# # # b = 5
# # # print(a & b)

# # # x = 5
# # # y = 3
# # # print(x | y)


# # # x = 6
# # # y = 3
# # # print(x ^ y)


# # # x = 5
# # # print(~x)


# # # x = 4
# # # print(x << 2)


# # # a = 5
# # # b = 4

# # # print(a & b)

# # # output 

# # #   5 = 101
# # #   4 = 100
# # #       ---
# # #   & = 100


# # F = 7
# # R = 9
# # print(F | R)
# # print(bin (F | R))
# # print(F & R)
# # print(bin (F & R))
# # print(F & R)
# # print(bin (F ^ R))
# # print( R >> 2)
# # print(F >> 2)
# # print(R << 2)
# # print(F << 2)



#      Operator	Naam	Kya karta hai	Natija
# &	AND	 Bit   tab 1 hota hai jab dono bits 1 hon	0101 & 0011       = 0001 → 1
# |	OR	 Bit   tab 1 hota hai agar koi ek bit bhi 1 ho	0101 | 0011     = 0111 → 7
# ^	XOR	 Bit 1 hota hai jab sirf ek bit 1 ho (dono ek jaise hon to 0)	0101 ^ 0011 = 0110 → 6
# ~	NOT	 Saare bits ulte kar deta hai	~5 → -6
# <<	 Left Shift	Bits ko left taraf khiskata hai	5 << 1 → 10
# >>	 Right Shift	Bits ko right taraf khiskata hai	5 >> 1 → 2


a = 5
b = 3

print(a & b)   # 1
print(a | b)   # 7
print(a ^ b)   # 6
print(~a)      # -6    ~ x = -(x+1)
print(a << 1)  # 10
print(a >> 1)  # 2