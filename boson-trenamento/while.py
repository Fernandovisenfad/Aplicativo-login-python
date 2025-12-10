#num = 1

#while(num <= 100): # while cria laço de seguencia
    #num += 1


nome = None

while True:
    print("digite seu nome ou X para parar")
    nome = input()
    if nome == "x" or nome == "X":
        break
        
    print(f"Bem vindo,{nome}")
