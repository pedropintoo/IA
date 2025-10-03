#encoding: utf8

# YOUR NAME: Pedro Miguel Azevedo Pinto
# YOUR NUMBER: 115304

# COLLEAGUES WITH WHOM YOU DISCUSSED THIS ASSIGNMENT (names, numbers):
# - ...
# - ...

from semantic_network import *
from constraintsearch import *
from bayes_net import *
from collections import Counter
from collections import defaultdict
from itertools import product, combinations

class MySN(SemanticNetwork):

    def __init__(self):
        SemanticNetwork.__init__(self)                        

    def query(self,entity,relname,root=True,cancel=[]):
        if root:
            assoc = [t for t in self.query_local() if isinstance(t.relation, Association)]            
            name_to_classes = defaultdict(list)
            
            for t in assoc:
                name_to_classes[t.relation.name].append(t.relation.__class__)
                
            most_common = {name: Counter(classes).most_common(1)[0][0] for name, classes in name_to_classes.items()}
            self.declarations = [d for d in self.declarations if not (isinstance(d.relation, Association) and most_common.get(d.relation.name) != d.relation.__class__)]
            
        local = self.query_local(e1=entity, relname=relname)
        local_names = []
        new_cancel = []
        
        if relname == 'member' or relname == 'subtype':
            return [t.relation.entity2 for t in local]  
        
        if local != []:  
            relation_class = local[0].relation.__class__
            if relation_class == AssocOne and relname not in cancel:
                hist = Counter([t.relation.entity2 for t in local]).most_common() # histogram, for each value: (value, count)
                local_names = [hist[0][0]] if hist else []
                new_cancel = cancel + [relname]
            elif relation_class == AssocNum and relname not in cancel:
                avg = sum(t.relation.entity2 for t in local if isinstance(t.relation.entity2, (int, float))) / len(local) if local else None
                local_names = [avg]
                new_cancel = cancel + [relname]
            elif relname not in cancel:
                local_names = [t.relation.entity2 for t in local]

        all_local = self.query_local(e1=entity)
        predecessors = {d.relation.entity2 for d in all_local if isinstance(d.relation, (Subtype, Member))} # must be a set to avoid duplicates
        for p in predecessors:
            temp = self.query(entity=p, relname=relname, root=False, cancel=new_cancel)
            local_names.extend([t for t in temp])
        return local_names
    
class MyBN(BayesNet):

    def __init__(self):
        BayesNet.__init__(self)
    
    def test_independence(self,v1,v2,given):
        if v1 == v2:
            return [], True

        variables = {v1, v2} | set(given)
        local_mothers = dict()
        undirected_graph = set()
        
        for v in variables: # Build the graph by adding edges to ancestors
            stack = [v]
            visited = set()
            visited_mothers = set()
            
            while stack:
                current_var = stack.pop()
                if current_var in visited:
                    continue
                visited.add(current_var)
                
                (mtrue, mfalse, _) = self.dependencies.get(current_var, [(None, None, None)])[0] # Add edges to all ancestors
                ancestors = mtrue + mfalse
                
                if ancestors == []:
                    continue # No ancestors
                
                stack.extend([a for a in ancestors if a not in visited_mothers])            # Add ancestors to the stack           
                visited_mothers.update(ancestors)                                           # Add ancestors to the visited set of mothers
                undirected_graph.update((current_var, ancestor) for ancestor in ancestors)  # Add edges between current variable and ancestors
                local_mothers[current_var] = mtrue + mfalse                                 # Store the ancestors of the current variable
        
        for mothers in local_mothers.values(): # Add edges between all pairs of mother variables
            undirected_graph.update((m1, m2) for m1, m2 in combinations(mothers, 2))
               
        undirected_graph = {(a, b) for a, b in undirected_graph if a not in given and b not in given} # Remove edges involving variables in 'given'
        
        stack = [v1] # Check if there is a path between v1 and v2
        visited = set()
        while stack: 
            node = stack.pop()
            if node == v2:
                return list(undirected_graph), False  # Path found, not independent
            if node not in visited:
                visited.add(node)
                stack.extend([v for v in variables if (node, v) in undirected_graph or (v, node) in undirected_graph]) # Graph is undirected, so we need to check both directions
        return list(undirected_graph), True  # No path found, independent        

class MyCS(ConstraintSearch):

    def __init__(self,domains,constraints):
        ConstraintSearch.__init__(self,domains,constraints)

    def search_all(self,domains=None):
        if domains is None:
            domains = self.domains

        assignments = {}
        for var, vals in domains.items():
            length = len(vals)
            if length == 0:
                return []  # One of the variables has no values left
            elif length == 1:
                assignments[var] = vals[0]

        if len(assignments) == len(domains): # If all variables are assigned
            if all(self.constraints[(var1, var2)](var1, assignments[var1], var2, assignments[var2]) for var1, var2 in self.constraints):
                return [assignments]
            return []

        var = min((var for var in domains if len(domains[var]) > 1), key=lambda v: len(domains[v]))
        solutions = []
        for val in domains[var]:
            newdomains = domains.copy() # shallow copy
            newdomains[var] = [val]
            self.propagate(newdomains, var)
            branch_solutions = self.search_all(newdomains)
            solutions.extend(branch_solutions)
        return solutions

def handle_ho_constraint(domains,constraints,variables,constraint):    
    aux_name = "".join(variables) ## 1. Create a new variable name
    domains[aux_name] = [val for val in product(*(domains[v] for v in variables)) if constraint(val)] ## 2. Add the new variable to the domains
    for idx, v in enumerate(variables):
        constraints[(aux_name,v)] = lambda aux_name, aux_val, v, val, idx=idx: val == aux_val[idx] and constraint(aux_val)
        constraints[(v,aux_name)] = lambda v, val, aux_name, aux_val, idx=idx: val == aux_val[idx] and constraint(aux_val)
