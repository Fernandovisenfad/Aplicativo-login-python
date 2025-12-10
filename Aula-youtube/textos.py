# Exercicios:

nome = "Fernando Aparecido Visenfad"
email = "fernando.visenfad@gmail.com"

# extrair o servidor do email 
posicao = email.find("@") 
servidor = email [posicao:]
print(servidor)

# pegar o 1 nome do usuario
posicao = nome.find(" ")
primeiro_nome = nome [:posicao]
print(primeiro_nome)


# contrua mensagem: usuario cadastrado com sucesso com email tal 

mensagem = f"Usuario {primeiro_nome} cadastrado com sucesso com o email: {email}"
print(mensagem)

# contrua uma mensagem : dizendo enviamos um link de confirmação para o email f*****@gmail.com
primeira_letra = email [0]

