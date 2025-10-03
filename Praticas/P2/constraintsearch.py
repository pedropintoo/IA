# Pesquisa para resolucao de problemas de atribuicao
# 
# Introducao a Inteligencia Artificial
# DETI / UA
#
# (c) Luis Seabra Lopes, 2012-2019
#


class ConstraintSearch:

    # domains é um dicionário com o domínio de cada variável;
    # constaints e' um dicionário com a restrição aplicável a cada aresta;
    def __init__(self,domains,constraints):
        self.domains = domains
        self.constraints = constraints
        self.calls = 0

    # domains é um dicionário com os domínios actuais
    # de cada variável
    # ( ver acetato "Pesquisa com propagacao de restricoes
    #   em problemas de atribuicao - algoritmo" )
    def search(self,domains=None):
        self.calls += 1 
        
        if domains==None:
            domains = self.domains

        # se alguma variavel tiver lista de valores vazia, falha
        if any([lv==[] for lv in domains.values()]):
            return None

        # se nenhuma variavel tiver mais do que um valor possivel, sucesso
        if all([len(lv)==1 for lv in list(domains.values())]):
            return { v:lv[0] for (v,lv) in domains.items() }
       
        # continuação da pesquisa
        # ( falta fazer a propagacao de restricoes )
        for var in domains.keys():
            if len(domains[var])>1:
                for val in domains[var]:
                    newdomains = dict(domains) # copia
                    newdomains[var] = [val] # restrinjo o contradominio a apenas 1 cor
                    
                    ## TODO: posso tirar o [val] das listas vizinhas
                    # pega no newdomain e propaga a restricao para a vizinhanca
                    # usar o: self.constraints

                    if newdomains := self.propagate(newdomains, var, val):
                        solution = self.search(newdomains) # faco pesquisa
                        if solution != None: # todas as listas verificam restricoes
                            return solution
        return None


    # recebe o new domain
    # limpa o domain garantindo que nao ha valores repetidos
    
    def propagate(self, domain, var, val):
        for other_var, other_domain in domain.items():
            if other_var == var:
                continue
            
            for (var1, var2), constraint in self.constraints.items():
                if (var1, var2) != (var, other_var) and (var2, var1) != (other_var, var):
                    continue
                
                domain[other_var] = [other_val for other_val in other_domain if constraint(var, val, other_var, other_val)]

                if not domain[other_var]:
                    return None    

        return domain

    