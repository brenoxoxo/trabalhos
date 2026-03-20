# Leitura das coordenadas X e Y
X = int(input())
Y = int(input())

# Verificação do quadrante ou eixo
if X == 0 or Y == 0:
    print("eixos")
elif X > 0 and Y > 0:
    print("Q1")
elif X < 0 and Y > 0:
    print("Q2")
elif X < 0 and Y < 0:
    print("Q3")
else:
    print("Q4")