a1 = int(input()) #10
a2 = int(input()) #20
a3 = int(input()) #30

t1 = a2*2 + a3*4  # -> t1 = 20*2 + 30*2 = 100
t2 = a1*2 + a3*2  # -> t2 = 10* + 30*2 = 80
t3 = a2*2 + a1*4  # -> t3 = 20*2 + 10*4 = 80

if t1<=t2 and t1<=t3:
    print(t1)
elif t2<=t1 and t2<=t3:
    print(t2) # imprimindo esse aqui
else:
    print(t3)