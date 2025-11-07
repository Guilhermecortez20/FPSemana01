
characters = []

for i in range(3):
    print(f"\nPersonagem {i + 1}:")
    nome = input("Nome: ")
    Ataque = int(input("Ataque: "))
    Defesa = int(input("Defesa: "))
    characters.append([nome, (Ataque, Defesa)])


print("\nEstrutura final:")
print(characters)

Ataque = max(characters, key=lambda c: c[1][0])
Defesa = max(characters, key=lambda c: c[1][1])

print(f"\n Ataque {Ataque[1][0]} ({Ataque[0]})")
print(f" Defesa {Defesa[1][1]} ({Defesa[0]})")
