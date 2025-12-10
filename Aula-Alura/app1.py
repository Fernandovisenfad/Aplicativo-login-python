
import os # Importando uma biblioteca no python para limpar a tela.

print("𝕤𝕒𝕓𝕠𝕣 𝕖𝕩𝕡𝕣𝕖𝕤𝕤 \n")
print("1. Cadastrar Restaurante")
print("2. Listar Restaurante")
print("3. Ativar Restaurante")
print("Sair")

opcao_escolida = int(input("Escolha uma opção: ")) # opcao_escolida - variavel :: input solicitar que digite:
print(f"Voce escolheu a opção: {opcao_escolida}", ) # print mostrar na tela

def finalizar_app(): # def significa definir uma função
    os.system ("cls") # determinando o comando que ele vai executar
    print("Finalizando o app\n")

                                


if opcao_escolida == 1: # if primeira condição
    print("Cadastrar restaurante")
elif opcao_escolida == 2: #elif condições intermediarias (quando quiser)
    print("Listar restaurante")
elif opcao_escolida == 3:
    print("Ativar restaurante") 
else:                           # else caso nenhuma condição anterior seja verdadeira
    finalizar_app()       
    

def main():
     #criando uma função

if __name__ == "__main__":
    main()


 