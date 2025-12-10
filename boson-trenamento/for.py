# palavra = "Fernando"
# for letra in palavra:# usando for e in 
#     print(letra)

# for numero in range(1,11): # gerar faixa de valor 
#     print (numero)

# nome = input("digite seu nome")
# for x in range (10):
#     print(f'{x+1} {nome}')
# nome = input("digite seu nome")
# for x in range (1000):
#      print(f'{x+1} {nome}')

pedras = ("rubi","esmeralda","safira","diamante","quartzo","turmalina")
for pedra in pedras:
    if pedra == "quartzo":
        continue
    print(pedra)