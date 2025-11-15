def main ():
    numero = 8
    i = 10
    while i > 0:
        if i % 2 != 0:
            print(f"{numero} x {i} = {numero * i}")
        i -= 1

if __name__ == "__main__":
    main()