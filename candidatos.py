#Renata Cristina Gomes da Silva 1172742-2
def calcular():
  candidatos = {1: "Renata", 2: "Cristina", 3: "Selma", 4: "Cauã"}
  votos_candidatos = {candidato: 0 for candidato in candidatos.values()}
  votos_nulos = 0
  votos_brancos = 0
  votos = 0

  print("\nTabela de candidatos: \n1 - Renata\n2 - Cristina\n3 - Selma\n4 - Cauã\n5 - Voto nulo\n6 - Voto em branco\n0 - Sair da votação")
  while True:
    voto = int(input("Escolha o número do candidato de 1 a 4, voto nulo - 5, ou voto em branco - 6:\n"))

    if voto == 0:
      break
    if voto >= 1 and voto <= 4:
      votos_candidatos[candidatos[voto]] += 1
    elif voto == 5:
      votos_nulos += 1
    elif voto == 6:
      votos_brancos += 1

    votos += 1

  porcentagem_de_votos_nulos = (votos_nulos / votos) * 100
  porcentagem_de_votos_brancos = (votos_brancos / votos) * 100

  print("\nO resultado da eleição foi:")
  print("-" * 30)

  for candidato, votos in votos_candidatos.items():
    print(f"{candidato}: {votos} votos")

  print(f"Quantidade de votos nulos: {votos_nulos}")
  print(f"Quantidade de votos em branco: {votos_brancos}")

  print(f"Percentual de votos nulos: {porcentagem_de_votos_nulos:.2f}%")
  print(f"Percentual de votos em branco: {porcentagem_de_votos_brancos:.2f}%")

  vencedor = max(votos_candidatos, key=votos_candidatos.get)
  print(f"\nO candidato vencedor foi: {vencedor}")


calcular()
