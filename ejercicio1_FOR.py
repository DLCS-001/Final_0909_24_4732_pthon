def main():
    numero = 8
    for i in range(10, 0, -1):
        if i % 2 == 0:
            print(f"{numero} x {i} = {numero * i}")


if __name__ == "__main__":
    main()