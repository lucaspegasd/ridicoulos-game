# ------------------------------------------------------------
# 1) Guardar as perguntas
# ------------------------------------------------------------

perguntas = [
    {"enunciado": "Quantos animais Moisés levou para a arca?",
     "resposta": 0,
     "explicacao": "Foi Noé, não Moisés — Moisés levou 0 animais para a arca."},

    {"enunciado": "Se você chamar o rabo de um cachorro de perna, quantas pernas ele terá?",
     "resposta": 4,
     "explicacao": "Chamar o rabo de perna não o torna uma perna. Ele continua tendo 4."},

    {"enunciado": "Quantos aniversários uma pessoa tem?",
     "resposta": 1,
     "explicacao": "Aniversário é o dia em que você nasceu — só existe um. O resto são comemorações."},

    {"enunciado": "Quantas vezes você pode tirar 1 de 100?",
     "resposta": 1,
     "explicacao": "Só uma vez: depois disso você estaria tirando 1 de 99, de 98, etc."},

    {"enunciado": "Um médico lhe dá 3 comprimidos e manda tomar um a cada 30 minutos. Em quantos minutos você toma o último?",
     "resposta": 60,
     "explicacao": "1º agora (0 min), 2º em 30 min, 3º em 60 min. Total: 60 minutos."},

    {"enunciado": "Um pastor tem 17 ovelhas. Todas morrem menos 9. Quantas sobram?",
     "resposta": 9,
     "explicacao": "'Menos 9' = exceto 9. Sobram 9 ovelhas vivas."},

    {"enunciado": "Quantos meses têm 28 dias?",
     "resposta": 12,
     "explicacao": "Todos os 12 meses têm pelo menos 28 dias."},

    {"enunciado": "Você está em terceiro lugar numa corrida e ultrapassa o segundo. Em que posição fica?",
     "resposta": 2,
     "explicacao": "Você assume o lugar de quem estava em 2º — agora é você em 2º."},

    {"enunciado": "Quantos animais de cada espécie Adão levou para a arca?",
     "resposta": 0,
     "explicacao": "Foi Noé quem levou os animais. Adão levou 0."},

    {"enunciado": "Um avião cai na fronteira entre Brasil e Argentina. Em qual país enterram os sobreviventes?",
     "resposta": 0,
     "explicacao": "Sobreviventes não se enterram. A resposta é 0 (nenhum país)."},

    {"enunciado": "Quantos buracos uma camiseta tem?",
     "resposta": 8,
     "explicacao": "Pescoço, 2 mangas, 1 base = 4 aberturas = 8 buracos (cada abertura tem entrada e saída)."},

    {"enunciado": "Se uma galinha e meia põe um ovo e meio em um dia e meio, quantos ovos 3 galinhas põem em 3 dias?",
     "resposta": 6,
     "explicacao": "Cada galinha põe 1 ovo por dia. 3 galinhas × 3 dias = 6 ovos... espera, 1 galinha = 1 ovo/dia, então 3 × 3 = 6. Certo."},

    {"enunciado": "Um fazendeiro tem 10 vacas. Todas menos 7 fogem. Quantas ficam?",
     "resposta": 7,
     "explicacao": "'Menos 7' = exceto 7. Ficam 7 vacas."},

    {"enunciado": "Quantos filhos uma mulher sem filhos tem?",
     "resposta": 0,
     "explicacao": "A própria pergunta diz: sem filhos = 0 filhos."},

    {"enunciado": "Você entra em um quarto com um fósforo, uma vela, uma lareira e uma lamparina. O que acende primeiro? (responda com número: 1)",
     "resposta": 1,
     "explicacao": "O fósforo! Você acende o fósforo antes de acender qualquer outra coisa."},

    {"enunciado": "Quantos pares há em uma dúzia?",
     "resposta": 6,
     "explicacao": "Dúzia = 12. 12 ÷ 2 = 6 pares."},

    {"enunciado": "Um relógio bate 6 vezes em 5 segundos. Em quantos segundos bate 12 vezes?",
     "resposta": 11,
     "explicacao": "6 badaladas = 5 intervalos (1 s cada). 12 badaladas = 11 intervalos = 11 segundos."},

    {"enunciado": "Quantas letras há na resposta desta pergunta? (a resposta é a palavra 'cinco')",
     "resposta": 5,
     "explicacao": "C-I-N-C-O = 5 letras."},

    {"enunciado": "Se hoje é terça-feira, daqui a 100 dias será qual dia? (dom=0, seg=1, ter=2, qua=3, qui=4, sex=5, sáb=6)",
     "resposta": 4,
     "explicacao": "Terça = dia 2. 2 + 100 = 102. 102 % 7 = 4 = quinta-feira."},

    {"enunciado": "Quantos números existem entre 1 e 1?",
     "resposta": 0,
     "explicacao": "Entre 1 e 1 não há nenhum número — o intervalo é vazio."},

    {"enunciado": "Um trem elétrico vai para o norte. O vento sopra para o sul. Para onde vai a fumaça? (responda com número: 0)",
     "resposta": 0,
     "explicacao": "Trem elétrico não solta fumaça. A resposta é 0 (nenhuma direção)."},

    {"enunciado": "Quantas patas há em 4 cachorros e 0 gatos?",
     "resposta": 16,
     "explicacao": "4 cachorros × 4 patas = 16 patas. 0 gatos não mudam nada."},

    {"enunciado": "Você ultrapassa o último colocado numa corrida. Em que posição fica? (se impossível, responda 0)",
     "resposta": 0,
     "explicacao": "Impossível — se você ultrapassa o último, você seria o último. Não existe posição abaixo do último."},

    {"enunciado": "Quantos segundos faltam para meia-noite às 23:59?",
     "resposta": 60,
     "explicacao": "23:59:00 até 00:00:00 = 60 segundos."},

    {"enunciado": "Um pato põe ovos na divisa do Brasil com o Paraguai. De quem são os ovos? (responda com número: 0)",
     "resposta": 0,
     "explicacao": "Patos não pertencem a países. Os ovos são do pato — resposta 0 (de nenhum país)."},
]


# ------------------------------------------------------------
# 2) Mostrar UMA pergunta na tela
# ------------------------------------------------------------

def mostrar_pergunta(pergunta):
    print(pergunta["enunciado"])
    escolha = int(input("Sua resposta (número): "))
    return escolha


# ------------------------------------------------------------
# 3) Descobrir se a pessoa acertou
# ------------------------------------------------------------

def verificar_resposta(pergunta, escolha):
    if escolha == pergunta["resposta"]:
        print("✓ Correto!\n")
        return True
    else:
        print(f"✗ Errado! Resposta certa: {pergunta['resposta']}")
        print(f"  → {pergunta['explicacao']}\n")
        return False


# ------------------------------------------------------------
# 4) Jogar TODAS as perguntas e somar os pontos
# ------------------------------------------------------------

def jogar():
    pontos = 0

    for i, pergunta in enumerate(perguntas):
        print(f"--- Pergunta {i + 1} de {len(perguntas)} ---")
        escolha = mostrar_pergunta(pergunta)
        if verificar_resposta(pergunta, escolha):
            pontos += 1

    # ------------------------------------------------------------
    # 5) Mostrar o resultado final
    # ------------------------------------------------------------

    total = len(perguntas)
    print("=" * 40)
    print(f"Resultado: {pontos} de {total} pontos")

    if pontos == total:
        print("Perfeito! Você acertou tudo!")
    elif pontos >= total * 0.7:
        print("Muito bem! Você foi bem.")
    elif pontos >= total * 0.4:
        print("Razoável. Vale rever as que errou!")
    else:
        print("Não foi dessa vez. Tenta de novo!")

    print("=" * 40)


# ------------------------------------------------------------
# Rodar o jogo
# ------------------------------------------------------------

jogar()