# Declara a variável
nome=input("diga o seu nome-->")

#exibe o resultado (nome em maiusculo e minusculo)
print(nome.upper())
print(nome.lower())

# Declara a variável de qu7antas letras tem o nome
xletras=len(nome.strip())

# Exibe resultado
print("seu nome tem",xletras,"letras")

# Declara quantas letras tem no segundo nome
nome2=nome.split()

# Exibe resultado
print(len(nome2[0]))