def calculadora():
    print("Calculadora Simples\nOperações disponíveis: +  -  *  / \n")
    while True :  
        try:
            num1 = float(input("Digite o primeiro número: "))
            operacao = input("\nDigite a operação (+ - * /): ")
            num2 = float(input("\nDigite o segundo número: "))

            if operacao == "+":
                resultado = num1 + num2
            elif operacao == "-":
                resultado = num1 - num2
            elif operacao == "*":
                resultado = num1 * num2
            elif operacao == "/":
                if num2 != 0:
                    resultado = num1 / num2
                else:
                    print("Erro: divisão por zero.")
                    return
            else:
                print("Operação inválida.")
                return

            print(f"Resultado: {resultado}")

        except ValueError:
            print("Entrada inválida. Digite apenas números.")


if __name__ == "__main__":
    calculadora()
