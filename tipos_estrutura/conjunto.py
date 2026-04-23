#conjunto 

conjunto_a = {1,2,3,4}
conjunto_b = {3,4,5,6,}

#uniao (juntar os dois conjuntos)
uniao = conjunto_a | conjunto_b
print(uniao)

#interseccao
interseccao = conjunto_a & conjunto_b
print(interseccao)

#diferenca (elementos que estao no conjunto_a , mas nao no conjunto_b)
difer = conjunto_a - conjunto_b
print(difer)

#diferenca simetrica (elementos que estao em ambos, nao sao exibidos)
difer_simetrica = conjunto_a ^ conjunto_b
print(difer_simetrica)