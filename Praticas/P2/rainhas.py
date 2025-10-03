
from constraintsearch import *

# COMO O DOMINIO SE RELACIONA COM AS RESTRICOES?
def queen_constraint(r1,c1,r2,c2):
    l1 = int(r1[1:])
    l2 = int(r2[1:])
    if c1==c2: # mesma coluna?
        return False
    if abs(l1-l2)==abs(c1-c2): # mesma diagonal?
        return False
    return True # nao se atacam

# CONTRADOMINIO!
def make_constraint_graph(n):
    queens = [ 'R'+str(i+1) for i in range(n) ] # com que rainhas se relacionam? 
    return { (X,Y):queen_constraint for X in queens for Y in queens if X!=Y } # Todas com todas!! (menos ela propria)

# DOMINIO!
def make_domains(n):
    queens = [ 'R'+str(i+1) for i in range(n) ] # uma rainha por linha
    cols = [ i+1 for i in range(n) ] # quais os valores possiveis para as colunas
    return { r:cols for r in queens }

cs = ConstraintSearch(make_domains(4),make_constraint_graph(4))

print(cs.search())

