def main():
    while True:
        print("Menu:")
        print("1. Opção 1")
        print("2. Opção 2")
        print("3. Sair")
        choice = input("Escolha uma opção: ")
        if choice == "1":
            print("Você escolheu a opção 1")
        elif choice == "2":
            print("Você escolheu a opção 2")
        elif choice == "3":
            break
        else:
            print("Opção inválida")

if __name__ == "__main__":
    main()