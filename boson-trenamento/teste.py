# criando a media de notas:
# variavel para cada nota  
# coloca todos os alunos . deixa a nota zerada 
# coloca a media - zearda tambem 
n1 = n2 = n3 = n4 = n5 = 0.0
media = 0.0
# float significa numero flutuante 0.1 - 2.3 etc 
# input significa para digitar a nota
n1 = float (input("Digite a nota "))
n2 = float (input("Digite a nota "))
n3 = float (input("Digite a nota "))
n4 = float (input("Digite a nota "))
n5 = float (input("Digite a nota "))

media = (n1+n2+n3+n4+n5)/5
print(media)
if (media >= 7):
    print ("Aluno aprovado com sucesso ! ")

if (media <=6):
    print("Aluno reprovado")



