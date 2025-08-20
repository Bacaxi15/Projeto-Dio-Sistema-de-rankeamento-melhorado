print ("Bem-vindo a Guilda Guerreiro")
nome = input("Digite o seu nome para entrar na guilda:")
valor_vitórias = 10 
valor_derrotas = 5

while True:
	while True:
		try:
			qtd_vitorias = int(input("Digite a sua quantidade de vitórias: "))
			if qtd_vitorias < 0:
				print("O valor não pode ser negativo. Tente novamente.")
			else:
				break  # Sai do loop se o número for válido
		except ValueError:
			print("Por favor, digite apenas números inteiros.")
			
	while True:
		try:
			qtd_derrotas = int(input("Digite sua quantidade de derrotas: "))
			if qtd_derrotas < 0:
				print("O valor não pode ser negativo. Tente novamente.")
			else:
				break
		except ValueError:
			print("Por favor, digite apenas números inteiros.")

	saldo = (qtd_vitorias * valor_vitórias) - (qtd_derrotas * valor_derrotas)
	if saldo <= 10:
		print ("O aventureiro", nome, "com saldo de", saldo, "é rank ferro")
	elif saldo >= 11 and saldo <= 20:
		print ("O aventureiro", nome, "com saldo de", saldo, "é rank bronze")
	elif saldo >= 21 and saldo <= 50:
		print ("O aventureiro", nome, "com saldo de", saldo, "é rank prata")
	elif saldo >= 51 and saldo <= 80:
		print ("O aventureiro", nome, "com saldo de", saldo, "é rank ouro")
	elif saldo >= 81 and saldo <= 90:
		print ("O aventureiro", nome, "com saldo de", saldo, "é rank diamante")
	elif saldo >= 91 and saldo <= 100:
		print ("O aventureiro", nome,"com saldo de", saldo,  "é rank lendário")
	elif saldo >= 101:
		print ("O aventureiro", nome, "com saldo de", saldo, "é rank imortal")

	continuar = input ("Deseja calcular outro jogador? (s/n):")
	if continuar.lower() !="s":
		break