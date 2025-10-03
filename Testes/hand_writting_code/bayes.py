import itertools

class BayesNet:

    def __init__(self, lst_prob=None):
        self.net = [] if not lst_prob else lst_prob

    def insert(self, prob):
        self.net.append(prob)

    def add(self, *args):
        self.insert(args)

    def get_ancestors(self, pred):
        for n in self.net:
            if n[0] == pred:
                an = []
                for f,_ in n[1]:
                    an.append(f)
                    an.extend(self.get_ancestors(f))
                return list(set(an))

        return []

    def joint_probability(self, conjunction):
        # conjunction = [(x,True), (y,False) ...]

        prob = 1.0
        
        for (var, value) in conjunction:
            for (v, f, p) in self.net:
                if var == v and all(i in conjunction for i in f):
                    prob *= p if value else 1-p 
        
        return prob     
                    
    def individual_probability(self, perm, value):

        ancestors = self.get_ancestors(perm)
        all_conjunctions = list(itertools.product([True, False], repeat=(len(ancestors))))
        
        prob = 0
        
        for conjunction in all_conjunctions:
            lst = list(zip(ancestors, conjunction))
            lst.append((perm, value)) # add the static x_i
            
            prob += self.joint_probability(lst)   
        
        return prob 

bayes = BayesNet()

a = 'a'
j = 'j'
m = 'm'
r = 'r'
t = 't'
F = False
T = True

bayes.insert((r, [], 0.001))

bayes.insert((t, [], 0.002))

bayes.insert((a, [(r,T),(t,T)], 0.95))       
bayes.insert((a, [(r,T),(t,F)], 0.94))       
bayes.insert((a, [(r,F),(t,T)], 0.29))      
bayes.insert((a, [(r,F),(t,F)], 0.001))       

bayes.insert((j, [(a,T)], 0.9)) 
bayes.insert((j, [(a,F)], 0.05)) 

bayes.insert((m, [(a,T)], 0.7)) 
bayes.insert((m, [(a,F)], 0.1)) 


print(bayes.get_ancestors(a))
print(bayes.get_ancestors(j))
print(bayes.get_ancestors(m))


print("joint probability: ",bayes.joint_probability([(j,T),(m,T),(a,T),(t,F),(r,F)]))




bn = BayesNet()

#variables = ['sc', 'pt', 'cp', 'fr', 'pa', 'cnl']

bn.add('pt', [], 0.05)
bn.add('sc', [], 0.6)

bn.add('cnl', [('sc',True)], 0.9)
bn.add('cnl', [('sc',False)], 0.001)

bn.add('cp', [('sc',True), ('pa', True)], 0.02)
bn.add('cp', [('sc',True), ('pa', False)], 0.01)
bn.add('cp', [('sc',False), ('pa', True)], 0.011)
bn.add('cp', [('sc',False), ('pa', False)], 0.001)

bn.add('pa', [('pt',True)], 0.25)
bn.add('pa', [('pt',False)], 0.004)

bn.add('fr', [('pt',True), ('pa', True)], 0.9)
bn.add('fr', [('pt',True), ('pa', False)], 0.9)
bn.add('fr', [('pt',False), ('pa', True)], 0.10)
bn.add('fr', [('pt',False), ('pa', False)], 0.01)


print(bn.individual_probability("pa", True))


