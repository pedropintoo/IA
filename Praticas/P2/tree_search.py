
# Module: tree_search
# 
# This module provides a set o classes for automated
# problem solving through tree search:
#    SearchDomain  - problem domains
#    SearchProblem - concrete problems to be solved
#    SearchNode    - search tree nodes
#    SearchTree    - search tree with the necessary methods for searhing
#
#  (c) Luis Seabra Lopes
#  Introducao a Inteligencia Artificial, 2012-2020,
#  Inteligência Artificial, 2014-2023

from abc import ABC, abstractmethod

# Dominios de pesquisa
# Permitem calcular
# as accoes possiveis em cada estado, etc
class SearchDomain(ABC):

    # construtor
    @abstractmethod
    def __init__(self):
        pass

    # lista de accoes possiveis num estado
    @abstractmethod
    def actions(self, state):
        pass

    # resultado de uma accao num estado, ou seja, o estado seguinte
    @abstractmethod
    def result(self, state, action):
        pass

    # custo de uma accao num estado
    @abstractmethod
    def cost(self, state, action):
        pass

    # custo estimado de chegar de um estado a outro
    @abstractmethod
    def heuristic(self, state, goal):
        pass

    # test if the given "goal" is satisfied in "state"
    @abstractmethod
    def satisfies(self, state, goal):
        pass


# Problemas concretos a resolver
# dentro de um determinado dominio
class SearchProblem:
    def __init__(self, domain, initial, goal):
        self.domain = domain
        self.initial = initial
        self.goal = goal
    def goal_test(self, state):
        return self.domain.satisfies(state,self.goal)

# Nos de uma arvore de pesquisa
class SearchNode:
    def __init__(self, state, parent, cost=0, heuristic=None, action=None): 
        self.state = state
        self.parent = parent
        self.depth = self.parent.depth + 1 if parent != None else 0
        self.cost = cost # nao e calculado aqui porque o cost() esta no dominio!
        self.heuristic = heuristic
        self.action = action
    def __str__(self):
        return "no(" + str(self.state) + "," + str(self.parent) + ")"
    def __repr__(self):
        return str(self)
    
    
    def in_parent(self, newstate):
        if self.parent == None:
            return False
        
        ## IMPORTANT!!!
        if all(s in self.parent.state for s in newstate):
            return True
        
        return self.parent.in_parent(newstate)

# Arvores de pesquisa
class SearchTree:

    # construtor
    def __init__(self,problem, strategy='breadth'): 
        self.problem = problem
        root = SearchNode(problem.initial, None, 0)
        self.open_nodes = [root]
        self.strategy = strategy
        self.solution = None
        self.non_terminals = 0
        self.highest_cost_nodes = [root]
        self.average_depth = 0
    
    @property 
    def avg_branching(self):
        return (self.terminals + self.non_terminals - 1) / self.non_terminals
     
    @property
    def terminals(self):
        return len(self.open_nodes) + 1
    
    @property
    def total_nodes(self):
        return self.terminals + self.non_terminals
    
    @property
    def length(self):
        return self.solution.depth

    @property
    def cost(self):
        return self.solution.cost

    # obter o caminho (sequencia de estados) da raiz ate um no
    def get_path(self, node):
        if node.parent == None:
            return [node.state]
        path = self.get_path(node.parent)
        path += [node.state]
        return (path)
    
    def get_plan(self, node):
        if node.parent == None:
            return []
        plan = self.get_plan(node.parent)
        plan += [node.action]
        return (plan)

    @property
    def plan(self):
        return self.get_plan(self.solution)

    # procurar a solucao
    def search(self, limit=None):
        while self.open_nodes != []:
            node = self.open_nodes.pop(0) # don't forgot this pop! in self.terminals
            if self.problem.goal_test(node.state):
                self.solution = node
                return self.get_path(node)

            self.non_terminals += 1
            
            if limit != None and node.depth >= limit:
                continue
            
            lnewnodes = [] # lower nodes!
            for act in self.problem.domain.actions(node.state): # get the next possible actions!
                newstate = self.problem.domain.result(node.state,act)
                if node.in_parent(newstate):
                    continue
                cost = node.cost + self.problem.domain.cost(node.state, act)
                newnode = SearchNode(
                    newstate, 
                    node, 
                    cost,
                    heuristic=self.problem.domain.heuristic(newstate, self.problem.goal),
                    action=act
                )
                lnewnodes.append(newnode)
                
                if cost > self.highest_cost_nodes[0].cost:
                    self.highest_cost_nodes = [newnode]
                    
                elif cost == self.highest_cost_nodes[0].cost:
                    self.highest_cost_nodes.append(newnode)
                
                self.average_depth = self.average_depth * ((self.total_nodes-1)/self.total_nodes) + newnode.depth * (1/self.total_nodes)    
                        
            self.add_to_open(lnewnodes)
        return None
    
    # juntar novos nos a lista de nos abertos de acordo com a estrategia
    def add_to_open(self,lnewnodes):
        if self.strategy == 'breadth':
            self.open_nodes.extend(lnewnodes)
        elif self.strategy == 'depth':
            self.open_nodes[:0] = lnewnodes
        elif self.strategy == 'uniform':
            self.open_nodes.extend(lnewnodes)
            h = lambda x: 0
            g = lambda x: x.cost
            f = lambda x: h(x) + g(x)
            self.open_nodes.sort(key=lambda node: f(node))
        elif self.strategy == 'greedy':
            self.open_nodes.extend(lnewnodes)
            h = lambda x: x.heuristic
            g = lambda x: 0
            f = lambda x: h(x) + g(x)
            self.open_nodes.sort(key=lambda node: f(node))
        elif self.strategy == 'a*':
            self.open_nodes.extend(lnewnodes)
            h = lambda x: x.heuristic
            g = lambda x: x.cost
            f = lambda x: h(x) + g(x)
            self.open_nodes.sort(key=lambda node: f(node))    
        