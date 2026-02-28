import random

with open("lista.txt", "r", encoding="utf-8") as f:
    palavras = [linha.strip() for linha in f if linha.strip()]

palavra = random.choice(palavras)

letras_usuario = []

chances = 10

ganhou = False


while True:

    

    for letra in palavra:

        if letra.lower() in letras_usuario:

            print(letra, end=" ")

        else:

            print("_", end=" ")

    print(f"Você tem {chances} chances")

    tentativa = input("Escolha uma letra para adivinhar: ")

    letras_usuario.append(tentativa.lower())

    if tentativa.lower() not in palavra.lower():

        chances -= 1

    ganhou = True

    for letra in palavra:

        if letra.lower() not in letras_usuario:

            ganhou = False

    if chances == 0 or ganhou:

        break

if ganhou:

    print(f"Parabéns, você ganhou. A palavra era: {palavra}")

else:

    print(f"Você perdeu! A palavra era: {palavra}")

with open("resultados.txt", "a", encoding="utf-8") as f:
    f.write(f"Palavra: {palavra} | Resultado: {'Ganhou' if ganhou else 'Perdeu'} | Tentativas: {tentativa}\n")
