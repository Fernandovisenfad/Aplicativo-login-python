import os


print(' S̳a̳b̳o̳r̳ ̳E̳x̳p̳r̳e̳s̳s̳\n')
print('1. Listar Restaurante')
print('2. Ativar Restaurante')
print('3. Listar Restaurante')
print('Sair')

opcao_escolida = int (input ("Escolha a opção"))#print (f"Voce escolheu a opção {opcao_escolida}")


print (opcao_escolida == 1)
#print(type(opcao_escolida))
#print (type(1))

def encerrar_programa():
    os.system ("cls")
    print("encerrando o programa")

if opcao_escolida == 1:   # se substitui por (if) for igual a gente usa (==)
    print ('Cadastrar Restaurante')
elif opcao_escolida == 2:   
    print ('Listar Restaurante')   
elif opcao_escolida == 3:   
    print ('Ativar Restaurante')
elif opcao_escolida == 4:   
       finalizar_programa()
else:
    print ('Finalizar o programa')   
     
