def bubble_sirt(lista):
    n = len(lista) # Tamanho da lista atribuida à variável n
    for i in range(n): # i - index inicial do vetor
        for j in range(0, n-1):
            if lista[j] > lista[j+1]:
                lista[j], lista[j+1] = lista[j+1], lista[j]
    return lista
def main():
    n = int(input())
    numeros = list(map(int, input().split()))
    numeros_ordenados = numeros
    print(" ". join(map(str, bubble_sort(numeros_ordenados))))
if __name__ == "__main__":
    main()