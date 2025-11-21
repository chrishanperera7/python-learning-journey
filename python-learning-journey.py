#String Variable
name = "Chrishan"
print(name)

#Integer Variable
a = 20
b = 10

#Operators
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)
print(a // b)
print(a ** b)
print(a * name)
a += 10
print(a)
print(str(a) + name)

#boolean variables
t = True
f = False
age = 50
is_young = age < 18
print(is_young)

r = t and f
print(r)

r = t or f
print(r)

r = not f
print(r)

r = t ^ f
print(r)

#printing variable types variable types
print(type(name))
print(type(a))
print(type(t))

#multiple variable assignment
x, y, z = 5, 10, "abc"
print(x, y, z)