def main():
    suma = 0
    i = 1
    while i <= 30:
        if i % 2 != 0:
            suma += i
        i += 1
    print(f"La suma de los números impares del 1 al 30 es: {suma}")


if __name__ == "__main__":
    main()