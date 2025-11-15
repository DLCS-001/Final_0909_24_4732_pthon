def main():
    suma = 0
    for i in range(1, 31):
        if i % 2 == 0:
            suma += i
    print(f"La suma de los números pares del 1 al 30 es: {suma}")

if __name__ == "__main__":
    main()
