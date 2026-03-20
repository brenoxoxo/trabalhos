qtd_amigos = int(input())
pizza = qtd_amigos // 8 # // é uma divisão inteira

# Quando a divisão for exata
# Quando a divisão não for exata

if qtd_amigos % 8 == 0:
    print(pizza)
else:
    print(pizza + 1)