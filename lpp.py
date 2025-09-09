nome = input("Digite seu nome -> ").strip().upper()
qa = nome.count("A")
pp = nome.find("A")
up = nome.rfind("A")

print("O nome tem", qa, "letras A")

print("A primeira letra A aparece na posição", pp + 1)

print("A última letra A aparece na posição", up + 1)