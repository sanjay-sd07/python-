#star pattern

print("star pattern:")
for i in range(1,5):
    for j in range(0,i):
        print("*",end='')
    print()

#number pattern
    
print("number pattern:")
for i in range(0,6):
    for j in range(0,i):
        print(j,end='')
    print()

#alphabetic pattern
    
print("alpha pattern:")
h=65
for i in range(0,5):
    for j in range(0,i):
        b=chr(h)
        print(b,end='')
        h+=1
    print()
    
#star pattern (dec)
    
print("star pattern dec:")
for i in range(6,0,-1):
    for j in range(0,i):
        print("*",end='')
    print()

