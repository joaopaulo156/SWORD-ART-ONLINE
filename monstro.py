import random 

#opçeos
racas = ["Goblin dark", "Guinomio", "ladro", "assasino", "DRAGAO"]
classes = ["PERIGOSA", "SUAVE", "CORRE CORRE MUITO", "PERIGOZINHO"]

nome =["DESTRUIDOR ", "BEBE MAL ", "GOMES ", "MESTRE ","CARDINAL "]
sobrenome = ["DE MUNDOS", "DARK", "ESCURIDAO","Pereira"]

print("BEM VINDO MONSTRO FAÇA O SEU PIOR")

#Escolhas
raca_heroi = random.choice(racas)
classe_heroi = random.choice(classes)
nome_heroi = f"{random.choice(nome)}{random.choice(sobrenome)}"


#fixa Heroi
ficha_final = {
    "Nome": nome_heroi, 
    "Raça": raca_heroi,
    "Classe": classe_heroi, 
    "Força": random.randint(3, 20),
    "Inteligencia": random.randint(3, 20),
    "Destreza": random.randint(3, 20),
    "Maldade": random.randint(3, 20)
}

#mostrar
print("\n--NASCA MEU MONSTRO E ATRAPALHE OS HEOIS!!!--")
print(f"Nome:{ficha_final['Nome']}")
print(f"Raça:{ficha_final['Raça']}")
print(f"Classe:{ficha_final['Classe']}")
print("--STATUS APAREÇA A ESTA CRIATURA MALIGNA")
print(f"Força:{ficha_final['Força']}")
print(f"Inteligencia:{ficha_final['Inteligencia']}")
print(f"Destreza:{ficha_final['Destreza']}")
print(f"Maldade:{ficha_final['Maldade']}")

