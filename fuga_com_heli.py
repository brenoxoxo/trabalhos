def main():
    h,p,f,d = map(int, input().split())
    fuga = f
    while True:
        if fuga == h:
            print("S")
            break
        if fuga == p:
            print("N")
            break
        fuga = (fuga + d) % 16
if __name__ == '__main__':
    main()
'''
(1) % 16 = 1
(5) % 16 = 5
'''