a = int(input("Length of a, if it's the missing length, write 0: "))
b = int(input("Length of b, if it's the missing length, write 0: "))
c = int(input("Length of c, if it's the missing length, write 0: "))

if c == 0:
   c = (a ** 2 + b ** 2) ** 0.5
   print("The length of c is:", c)

elif a == 0:
   a = (c ** 2 - b ** 2) ** 0.5
   print("The length of a is:", a)

else:
   b = (c ** 2 - a ** 2) ** 0.5
   print("The length of b is:", b)