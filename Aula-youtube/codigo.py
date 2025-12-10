#print("Meu primeiro programa em python")### print("") imprime uma informação
#print ('29')
#print('Se inscreve no canal')



faturamento = 1430 ###  usando a variavel
custo = 733
novas_vendas = 500
faturamento = faturamento + novas_vendas # modificando a   variavel

taxa_imposto = 0.1 # numero decimal 
mensagem = "O faturamento foi de"
teve_lucro = True

imposto = taxa_imposto * faturamento
#numeros inteiros - int 
#numeros decimais - float
#textos - STR
#booleanos - true, falso

print ("faturamento",faturamento)
print('custo',custo)
print('lucro',faturamento-custo-imposto)
print("Nosso Faturamento total foi de",mensagem,faturamento)