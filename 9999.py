# Declara a variável
numero=input("digite um valor de 0 a 9999-->")

# Completa o número com 0
numero=numero.zfill(4)

# declara o resultado final (para de4finir o numero da dezena, centena e unidade)
print(f"unidade: {numero[3]}")
print(f"dezena: {numero[2]}")
print(f"centena: {numero[1]}")
print(f"milhar: {numero[0]}")