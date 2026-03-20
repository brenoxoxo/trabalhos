n1,n2 = input().split()
n1 = float(n1)
n2 = float(n2)

media = (n1+n2)/2
media = float(media)

if media >= 7:
    print("Aprovado")
elif 4 <= media < 7:
    print("Recuperacao")
else:
    print("Reprovado")
