def findsetbit(num):
    setplace = 1
    while num > 0:
        if num & 1:
            return setplace
        num >>=1
        setplace +=1

num = int(input("Enter your number:"))
print("The first set bit is in position",findsetbit(num))