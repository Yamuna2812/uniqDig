num=(input("Enter the numbers"))
print("the entered number is",num)
uniqDig=set(num)
print("set of num is:",uniqDig)
for elem in num:
    print(elem,"occurs",num.count(elem),"times")
