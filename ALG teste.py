class Vetor:
    def __init__(self, componentes):
        self.componentes = componentes

    def multiplicar_escalar(self, escalar):
        resultado = []

        for valor in self.componentes:
            resultado.append(valor * escalar)

        return Vetor(resultado)

    def somar(self, outro):
        resultado = []

        for i in range(len(self.componentes)):
            resultado.append(
                self.componentes[i] + outro.componentes[i]
            )

        return Vetor(resultado)

    def combinacao_linear(self, a, outro, b):
        v1 = self.multiplicar_escalar(a)
        v2 = outro.multiplicar_escalar(b)

        return v1.somar(v2)

    def __str__(self):
        return str(tuple(self.componentes))


def criar_vetor(dimensao):
    componentes = []

    print()

    for i in range(dimensao):
        valor = float(input(f"Digite a componente {i+1}: "))
        componentes.append(valor)

    return Vetor(componentes)


while True:

    print("\n====================")
    print(" MENU PRINCIPAL")
    print("====================")
    print("1 - Vetores R²")
    print("2 - Vetores R³")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "0":
        print("Programa encerrado.")
        break

    if opcao == "1":
        dimensao = 2

    elif opcao == "2":
        dimensao = 3

    else:
        print("Opção inválida!")
        continue

    print("\n====================")
    print(" OPERAÇÕES")
    print("====================")
    print("1 - Multiplicação por escalar")
    print("2 - Soma de vetores")
    print("3 - Combinação linear")

    operacao = input("Escolha: ")

    # Multiplicação por escalar
    if operacao == "1":

        print("\nDigite o vetor:")
        vetor = criar_vetor(dimensao)

        escalar = float(input("Digite o escalar: "))

        resultado = vetor.multiplicar_escalar(escalar)

        print("\nResultado:")
        print(resultado)

    # Soma
    elif operacao == "2":

        print("\nPrimeiro vetor:")
        v1 = criar_vetor(dimensao)

        print("\nSegundo vetor:")
        v2 = criar_vetor(dimensao)

        resultado = v1.somar(v2)

        print("\nResultado:")
        print(resultado)

    # Combinação linear
    elif operacao == "3":

        print("\nPrimeiro vetor:")
        v1 = criar_vetor(dimensao)

        print("\nSegundo vetor:")
        v2 = criar_vetor(dimensao)

        a = float(input("\nDigite o escalar a: "))
        b = float(input("Digite o escalar b: "))

        resultado = v1.combinacao_linear(a, v2, b)

        print("\nResultado:")
        print(resultado)

    else:
        print("Opção inválida!")