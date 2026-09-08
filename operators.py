#q1 find average of 3 numbers
a=int(input("Enter a 1st number:"))
b=int(input("Enter a 2nd number:"))
c=int(input("Enter a 3rd number:"))
d=a+b+c
e=3
f=d/e
print("Average of 3 numbers:",f)

#q2 find a area of circle
r=int(input("Enter a radius:"))
pi=3.14159
circle=pi*r**2
print(circle)

#find a area of square
a=int(input("Enter a value:"))
square=a**2
print(square)

#find a area of triangle
a=int(input("Enter a base value:"))
b=int(input("Enter a height value:"))
triangle=1/2*a*b
print(triangle)

#q3 cen to fah
a=int(input("Enterf a cen value;"))
b=a-32*9/5+32
print(b)

#q4 fah to cen
a=int(input("Enter a fah value:"))
b=a-32*5/9
print(b)

#q5 calculating simple intrest
p=int(input("Enetr a principal value:"))
r=int(input("Enter a rate value:"))
t=int(input("Enter a time:"))
si=p*r*t/100
print(si)
A=p+si
print("Total amount:",A)

#q6 calculate compound intrest
p=int(input("Enetr a principal value:"))
r=int(input("Enter a rate value:"))
t=int(input("Enter a time:"))
a=p*(1+r/100)**t
print(a)
ci=a-p
print("compound intrest:",ci)

#q7 swapping two number
a=int(input("Enter a 1st number:"))
b=int(input("Enter a 2nd number:"))
temp=a
a=b
b=temp
print(a,b)

#q8 without using temporary variable swapping
a=int(input("Enter a 1st number:"))
b=int(input("Enter a 2nd number:"))
a,b=b,a
print("After swapping:")
print("a=",a)
print("b=",b)

#q9 find square root of number
a=float(input("Enter a number:"))
square_root=a**0.5
print(square_root)

#q10 Display last digit number
num=int(input("Enter a numbers:"))
id=num%10
print(id)





