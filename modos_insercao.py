# Concatenando listas usando  o +
#
# lista1 = [1, 2, 3]
# lista2 = [4, 5, 6]
#
# resultado = lista1 + lista2
# print(resultado) # [1, 2, 3, 4, 5, 6]
# complexidade: 0( n + m ), são os tamanhos das listas.
from operator import index

# numeros.extend([40, 50]) # Adiciona os elementos separadamente
# print(numeros)


# concatenando listas usando o +.
#lista1 = [1, 2, 3]
#lista2 = [4, 5, 6]
#
#resultado = lista1 + lista2
#
#print(resultado)



#concatenando listas usando o .extend
# lista1 = [1, 2, 3]
# lista2 = [4, 5, 6]
# lista3 = ["a", "b", "c"]


# lista1.extend(lista2)
# print(lista1)
# print()
# lista1.extend(lista3)
# print(lista1)
# int(lista1)
# #Complexida: O(n + m) onde m e n são os tamanhos da lista




#Adicionar elementos com +=
# numeros = [10, 20, 30]
# # Adicionando multiplos elementos
# numeros += [40, 50, 60]
# print(numeros)
# Complexidade: O(k), semelhante ao .extend()



# # Adicionando lista dentro de outra lista
# # indexes:       0                  1         # Lista maior
# itens =[["item1", "item2"],["item3", "item4"]]
# # indexes:   0         1        0        1     # Lista menor
# #imprime todas as listas
# print(itens)
# # imprime itens do index 0 da lista maior
# print(itens[0])
# # imprime itens do index 1 da lista maior
# print(itens[1])
# # imprime itens do index 0 na posição 1
# print(itens[0][1])
# #imprime itens do index 1 na posição 1
# print(itens[1][1])
# # Complexidade: O(k), semelhante ao extend()


# Formas de remoção de elementos em uma lista
# Removendo último elemento pop()
# numeros = [10, 20, 30, 40, 50]
# ultimo = numeros.pop()
# print(ultimo)
# print(numeros)
# .pop() serve para apagar o último elemento da lista
# .pop() dentro dos parênteses coloca a parte da tabela a ser deletada
# Complexidade: O(1). pois a remoção do final da lista é direta.

# numeros = [10, 20, 30, 40, 50]
# removido = numeros.pop(2)
# print(removido)
# print(numeros)
# Complexidade: O(n) pode exigir deslocamento dos elementos.



#Removendo um elemento pelo valor (.remove(valor))
# numeros = [10, 20, 30, 40, 50]
# # Removendo valor expecífico
# numeros.remove(30)
# print(numeros)
# # Complexidade: O(n), pois a lista precisa ser percorrida para encontrar o valor
#
# # Removendo todos os elementos (.clear())
# numeros = [10, 20, 30, 40, 50]
# # Limpando a lista
# numeros.clear()
# print(numeros)
# # Complexidade:

# Removendo Elemento usando o del
# numeros = [10, 20, 30, 40, 50]
# del numeros[1]
# print(numeros)
# Complexidade: O(n), pois pode exigir deslocamento dos elementos.

# Removendo elementos de índices de 1 a 3 (20, 30, 40)
# numeros = [10, 20, 30, 40, 50]
# del numeros[1:4]
# print(numeros)





