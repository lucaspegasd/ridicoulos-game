
pontos = 0

for pergunta in perguntas:
    print("\n" + pergunta["enunciado"])

    for i, opcao in enumerate(pergunta["opcoes"], start=1):
        print(f"{i}. {opcao}")

    resposta = int(input("Digite o número da resposta: "))

    if resposta - 1 == pergunta["correta"]:
        print("Correto!")
        pontos += 1
    else:
        print("Errado!")

print(f"\nVocê fez {pontos} ponto(s) de {len(perguntas)} perguntas.")

if pontos == len(perguntas):
    print("Parabéns! Você acertou tudo, genial!")
elif pontos >= len(perguntas) // 2:
    print("Boa! Você foi muito bem!")
else:
    print("Da próxima vez vai ser melhor!")