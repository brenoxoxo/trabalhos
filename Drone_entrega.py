a = int(input())
b = int(input())
c = int(input())
h = int(input())
l = int(input())

if (a<=h and b<=l) or (b<=h and a<=l) or (c<=h and a<=l) or (c<=l and a<=h) or (b<=l and c<=h) or (b<=h and c<=l):
    print("S")
else:
    print("N")