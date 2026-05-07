def count1and0(n):
    ones = 0
    zeros = 0
    while n:
        if n&1 == 1:
            ones +=1
        else:
            zeros +=1
        n >>= 1
    print(f"The number of set bits : {ones}")
    print(f"The number of unset bits: {zeros}")
count1and0(9)