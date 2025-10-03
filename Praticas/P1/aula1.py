#Exercicio 1.1
def comprimento(lista):
    if lista == []:
        return 0
    return comprimento(lista[1:])+1

#Exercicio 1.2
def soma(lista):
	if lista == []:
		return 0
	return lista[0]+soma(lista[1:])

#Exercicio 1.3
def existe(lista, elem):
    if lista == []:
        return False
    return lista[0] == elem or existe(lista[1:], elem)

#Exercicio 1.4
def concat(l1, l2):
	if l1 == []:
		return l2
    
	l2[0:0] = [l1[-1]]
 
	return concat(l1[:-1], l2)


#Exercicio 1.5
def inverte(lista):
    if lista == []:
        return []
    return inverte(lista[1:]) + [lista[0]]

#Exercicio 1.6
def capicua(lista):
	if lista == [] or len(lista) == 1:
		return True
	return lista[0] == lista[-1] and capicua(lista[1:-1])


#Exercicio 1.7
def concat_listas(lista):
    if len(lista) == 1:
        return lista[0]
    return lista[0] + concat_listas(lista[1:])

#Exercicio 1.8
def substitui(lista, original, novo):
	if lista == []:
		return []
	if lista[0] == original:
		lista[0] = novo
	return [lista[0]] + substitui(lista[1:], original, novo)

#Exercicio 1.9
def fusao_ordenada(lista1, lista2):
	if lista1 == []:
		return lista2
	if lista2 == []:
		return lista1

	if lista1[0] < lista2[0]:
		return [lista1[0]] + fusao_ordenada(lista1[1:], lista2)
	
	return [lista2[0]] + fusao_ordenada(lista1, lista2[1:])

#Exercicio 1.10
def lista_subconjuntos(lista):
    # [] [1]
    # [] [1] [2] [2,1]
    # [] [1] [2] [2,1] [3] [1,3] [2,3] [1,2,3]
	if lista == []:
		return [[]]

	sub_result = lista_subconjuntos(lista[1:])
 
	def combinar(elem, lista):
		if lista == []:
			return []
		return [[elem] + lista[0]] + combinar(elem, lista[1:])

	return sub_result + combinar(lista[0], sub_result)	

#Exercicio 2.1
def separar(lista):
	if lista == []:
		return ([], [])

	a, b = lista[0]
	la, lb = separar(lista[1:])
 
	return ([a] + la, [b] + lb)

#Exercicio 2.2
def remove_e_conta(lista, elem):
	if lista == []:
		return ([], 0)
	
	nova_lista, counter = remove_e_conta(lista[1:], elem)
	if lista[0] == elem:
		counter += 1
	else:
		nova_lista = [lista[0]] + nova_lista
	return nova_lista, counter

#Exercicio 3.1
def cabeca(lista):
	if len(lista) == 0:
		return None
	return lista[0]

#Exercicio 3.2
def cauda(lista):
	if len(lista) == 0:
		return None
	return lista[1:]

#Exercicio 3.3
def juntar(l1, l2):
    #  assert mock_juntar([1,2,3], ['a','b','c']) == [(1, 'a'), (2, 'b'), (3, 'c')]
	if len(l1) != len(l2):
		return None # the error condition hear...

	if l1 == []:
		return []

	return [(l1[0], l2[0])] + juntar(l1[1:], l2[1:])

#Exercicio 3.4
def menor(lista):
	if lista == []:
		return None
	sub_result = menor(lista[1:])
	if sub_result == None or lista[0] < sub_result:
		return lista[0]
	return sub_result

#Exercicio 3.6
def max_min(lista):
	if lista == []:
		return None
	head = lista[0]
	if len(lista) == 1:
		return (head, head)

	t_max, t_min = max_min(lista[1:])
	
	v_min = head
	v_max = head
	if t_max > v_max:
		v_max = t_max
	if t_min < v_min:
		v_min = t_min
	
	return (v_max, v_min)
