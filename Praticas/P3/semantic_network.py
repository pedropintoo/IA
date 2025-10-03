

# Guiao de representacao do conhecimento
# -- Redes semanticas
# 
# Inteligencia Artificial & Introducao a Inteligencia Artificial
# DETI / UA
#
# (c) Luis Seabra Lopes, 2012-2020
# v1.9 - 2019/10/20
#


# Classe Relation, com as seguintes classes derivadas:
#     - Association - uma associacao generica entre duas entidades
#     - Subtype     - uma relacao de subtipo entre dois tipos
#     - Member      - uma relacao de pertenca de uma instancia a um tipo
#
from collections import Counter
from statistics import fmean

class Relation:
    def __init__(self,e1,rel,e2):
        self.entity1 = e1
#       self.relation = rel  # obsoleto
        self.name = rel
        self.entity2 = e2
    def __str__(self):
        return self.name + "(" + str(self.entity1) + "," + \
               str(self.entity2) + ")"
    def __repr__(self):
        return str(self)


# Subclasse Association
class Association(Relation):
    def __init__(self,e1,assoc,e2):
        Relation.__init__(self,e1,assoc,e2)

#   Exemplo:
#   a = Association('socrates','professor','filosofia')

####################### Exercicio 15 #######################
# Association with only one value
class AssocOne(Relation):
    def __init__(self, e1, assoc, e2):
        Relation.__init__(self, e1, assoc, e2)

# Association with numeric value
class AssocNum(Relation):
    def __init__(self, e1, assoc, e2):
        Relation.__init__(self, e1, assoc, e2)

############################################################

# Subclasse Subtype
class Subtype(Relation):
    def __init__(self,sub,super):
        Relation.__init__(self,sub,"subtype",super)


#   Exemplo:
#   s = Subtype('homem','mamifero')

# Subclasse Member
class Member(Relation):
    def __init__(self,obj,type):
        Relation.__init__(self,obj,"member",type)

#   Exemplo:
#   m = Member('socrates','homem')

# classe Declaration
# -- associa um utilizador a uma relacao por si inserida
#    na rede semantica
#
class Declaration:
    def __init__(self,user,rel):
        self.user = user
        self.relation = rel
    def __str__(self):
        return "decl("+str(self.user)+","+str(self.relation)+")"
    def __repr__(self):
        return str(self)

#   Exemplos:
#   da = Declaration('descartes',a)
#   ds = Declaration('darwin',s)
#   dm = Declaration('descartes',m)

# classe SemanticNetwork
# -- composta por um conjunto de declaracoes
#    armazenado na forma de uma lista
#
class SemanticNetwork:
    def __init__(self,ldecl=None):
        self.declarations = [] if ldecl==None else ldecl
    def __str__(self):
        return str(self.declarations)
    def insert(self,decl):
        self.declarations.append(decl)
    def query_local(self,user=None,e1=None,rel=None,e2=None,rel_type=None):
        self.query_result = \
            [ d for d in self.declarations
                if  (user == None or d.user==user)
                and (e1 == None or d.relation.entity1 == e1)
                and (rel == None or d.relation.name == rel)
                and (e2 == None or d.relation.entity2 == e2)
                and (rel_type == None or isinstance(d.relation,rel_type))]
        return self.query_result
    def show_query_result(self):
        for d in self.query_result:
            print(str(d))

    def list_associations(self):
        assoc = self.query_local(rel_type=Association)
        return {a.relation.name for a in assoc}

    def list_objects(self):
        members = self.query_local(rel_type=Member)
        return {m.relation.entity1 for m in members}        

    def list_users(self):
        return {d.user for d in self.declarations}
    
    def list_types(self):
        types = set()
        for d in self.declarations:
            if isinstance(d.relation, (Member, Subtype)):
                types.add(d.relation.entity2)
                if isinstance(d.relation, Subtype):
                    types.add(d.relation.entity1) # for non used types
        return types
    
    def list_local_associations(self, entity):
        assoc = self.query_local(e1=entity, rel_type=Association)
        return {a.relation.name for a in assoc}
    
    def list_relations_by_user(self, user):
        rel = self.query_local(user=user, rel_type=Relation)
        return {a.relation.name for a in rel}
    
    def associations_by_user(self, user):
        dec = self.query_local(user=user, rel_type=Association)
        return len({a.relation.name for a in dec})
    
    def list_local_associations_by_entity(self, entity):
        assoc = self.query_local(e1=entity, rel_type=Association)
        return {(a.relation.name, a.user) for a in assoc}
    
    def predecessor(self, a, b):
        local_predecessor = [d.relation.entity2 for d in self.query_local(e1=b, rel_type=(Member, Subtype))]
        
        if a in local_predecessor:
            return True
        
        return any(self.predecessor(a, l) for l in local_predecessor)
    
    def predecessor_path(self, a, b):
        local_predecessor = [d.relation.entity2 for d in self.query_local(e1=b, rel_type=(Member, Subtype))]
        
        if a in local_predecessor:
            return [a, b]
        
        for path in [self.predecessor_path(a, l) for l in local_predecessor]:
            if path:
                return path + [b]
        
        return None
    
    
    def query(self, e, assoc=None):        
        local = self.query_local(e1=e, rel=assoc, rel_type=Association)

        decl = self.query_local(e1=e, rel_type=(Member,Subtype))
        predecessors = [d.relation.entity2 for d in decl]

        for p in predecessors:
            local.extend(self.query(e=p, assoc=assoc))

        return local
    
    def query2(self, e, assoc=None):
        local = self.query_local(e1=e, rel=assoc) # both (Member, Subtype, Association)

        decl = self.query_local(e1=e, rel_type=(Member,Subtype))
        predecessors = [d.relation.entity2 for d in decl]

        for p in predecessors:
            local.extend(self.query(e=p, assoc=assoc))

        return local
    
    def query_cancel(self, e, assoc=None):
        local = self.query_local(e1=e, rel=assoc, rel_type=Association)
        local_assoc_names = [d.relation.name for d in local]

        decl = self.query_local(e1=e, rel_type=(Member,Subtype))
        predecessors = [d.relation.entity2 for d in decl]
    
        for p in predecessors:
            temp = self.query_cancel(e=p, assoc=assoc)
            local.extend(
                [t for t in temp if t.relation.name not in local_assoc_names]
            )

        return local

    def query_down(self, t, assoc=None, first=True):
        
        local = [] if first else self.query_local(e1=t, rel=assoc)

        local_descendent = [
            d.relation.entity1 
            for d in self.query_local(e2=t, rel_type=(Member, Subtype))
        ]
        
        for d in local_descendent:
            local.extend(self.query_down(t=d, assoc=assoc, first=False))
            
        return local
    
    def query_induce(self, e, assoc=None):
        decl = self.query_down(e, assoc)
        
        r = Counter([d.relation.entity2 for d in decl]).most_common(1)
        
        return r[0][0] if r else None
        
    def query_local_assoc(self, e, assoc=None):
        decl = self.query_local(e1=e, rel=assoc)

        hist = Counter([d.relation.entity2 for d in decl]).most_common() # histogram, for each value: (value, count)
        
        for d in decl:
            if isinstance(d.relation, AssocOne):
                """Average"""
                return hist[0][0], hist[0][1]/len(decl)
            elif isinstance(d.relation, AssocNum):
                """Sum"""
                return fmean([d.relation.entity2 for d in decl])
            elif isinstance(d.relation, Association):
                """sorted (val, freq) when total freq > 0.75"""
                
                def lim_gen(assoc):
                    lim = 0
                    for a,f in assoc:
                        yield a, f # restart from hear, when executed again
                        lim += f
                        if lim > 0.75:
                            return
                
                return list(lim_gen([(v, t/len(decl)) for v, t in hist]))

            return None
        
    def query_assoc_value(self, e, assoc=None):
        local_decl = self.query_local(e1=e, rel=assoc)
        
        local_hist = Counter([d.relation.entity2 for d in local_decl]).most_common()
        
        # first condition
        if local_hist and local_hist[0][1] == len(local_decl):
            return local_hist[0][0]
        
        # second condition
        inhered_decl = [h for h in self.query(e, assoc) if h not in local_decl]
        
        inhered_hist = Counter([d.relation.entity2 for d in inhered_decl]).most_common()
        
        if not local_decl:
            return inhered_hist[0][0]
        if not inhered_decl:
            return local_hist[0][0]
        
        # third condition
        