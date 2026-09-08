#q1 find remainder and quotient
m=int(input("Enter the m value:"))
n=int(input("Enter the n value:"))
o=m%n
p=m//n
if m>n:
    print("Remainder:",o)
    print("Quotient:",p)

#q2 give marks and display a grade
m=int(input("Enter a mark:"))
if m>90:
    print("A Grade")
elif m>80:
    print("B Grade")
elif m>60:
    print("C Grade")
elif m>=50:
    print("D Grade")
elif m<50:
    print("U Grade")

#q3 type:1 find positive or negative number
a=int(input("Enter a number:"))
if a>0:
    print("Positive number")
else:
    print("Negative number")

#type 2 find odd number or even number
a=int(input("Enter a number:"))
if a%2==0:
    print("even number")
else:
    print("odd number")

#type 3 pass or fail
m=int(input("Enter a mark:"))
if m>=45:
    print("PASS")
else:
    print("FAIL")

#type 4 find leap year or not
y=int(input("Enter a year:"))
if y%4==0:
    print("Leap year")
else:
    print("Not leap year")

#q4 find vowels and consonants
a=input("Enter a letter:")
if a=="A" or a=="a" or a=="E" or a=="e" or a=="I" or a=="i" or a=="O" or a=="o" or a=="U" or a=="u":
    print("Vowels")
else:
    print("Consonants")

#q5 find max of three number and min of three number
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
c=int(input("Enter third number:"))
# Find maximum
if a>=b and a>=c:
    maximum=a
elif b>=a and b>=c:
    maximum=b
else:
    maximum=c
# Find minimum
if a<=b and a<=c:
    minimum=a
elif b<=a and b<=c:
    minimum=b
else:
    minimum=c
print("Maximum =", maximum)
print("Minimum =", minimum)

#q6 program to prints the season for that month and day
month=int(input("Enter month (1-12):"))
day=int(input("Enter day:"))
if (month==12 and day>=21) or month==1 or month==2 or (month==3 and day<=20):
    print("Winter")
elif (month==3 and day>=21) or month==4 or month==5 or (month==6 and day<=20):
    print("Spring")
elif (month==6 and day>=21) or month==7 or month==8 or (month==9 and day<=22):
    print("Summer")
else:
    print("Autumn")

#q7 Find number of days in a month
month=int(input("Enter month number(1-12):"))
if month==2:
    print("Number of days=28")
elif month==4  or month==6 or month==9 or month==11:
    print("Number of days=30")
elif month >=1 and month <=12:
    print("Number of days=31")
else:
    print("Invalid month")

#q8 print “Hello” if a number entered by user is multiple of 5, otherwise print “Bye”
num=int(input("Enter a number:"))
if num%5==0:
    print("Hello")
else:
    print("Bye")

#q9 tem in degree Celsius of water and check whether it is boiling or not
temperature=float(input("Enter temperature in Celsius:"))
if temperature>=100:
    print("Water is boiling")
else:
    print("Water is not boiling")

#q10 calculate the charge for library
days=int(input("Enter number of days:"))
if days<=5:
    charge =days*2
elif days <=10:
    charge =(5*2)+((days-5)*3)
elif days<=15:
    charge =(5*2)+(5*3)+((days-10)*4)
else:
    charge =(5*2)+(5*3)+(5*4)+((days-15)*5)

print("Library charge = Rs.", charge)

# q11 police work eligible
age=int(input("Enter your age:"))
if age>=18:
    print("Eligible for police work")
else:
    print("Not eligible for police work")

#q12 give bonus to employee calculation
salary=float(input("Enter salary:"))
if salary>=20000:
    bonus=salary*10/100
else:
    bonus=salary*5/100

print("Bonus = Rs.",bonus)
print("Total salary = Rs.",salary+bonus)

#q13 accept the electric units from user and calculate the bills
units=int(input("Enter electricity units:"))
if units<=100:
    bill=units*1
elif units<=200:
    bill=(100 * 1)+((units-100)*2)
elif units<=300:
    bill=(100*1)+(100*2)+((units-200)*3)
else:
    bill=(100*1)+(100*2)+(100*3)+((units-300)*5)
print("Electricity bill = Rs.", bill)

#q14 check the validity of password input by users
password=input("Enter password:")
if len(password)>=8:
    print("Valid password")
else:
    print("Invalid password")


    







 
