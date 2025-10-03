import itertools

class BayesNet:

    def __init__(self, ldep=None):  # Why not ldep={}? See footnote 1.
        if not ldep:
            ldep = {}
        self.dependencies = ldep

    # The network data is stored in a dictionary that
    # associates the dependencies to each variable:
    # { v1:deps1, v2:deps2, ... }
    # These dependencies are themselves given
    # by another dictionary that associates conditional
    # probabilities to conjunctions of mother variables:
    # { mothers1:cp1, mothers2:cp2, ... }
    # The conjunctions are frozensets of pairs (mothervar,boolvalue)
    def add(self,var,mothers,prob):
        self.dependencies.setdefault(var,{})[frozenset(mothers)] = prob

    # Joint probability for a given conjunction of
    # all variables of the network
    def jointProb(self,conjunction):
        prob = 1.0
        for (var,val) in conjunction:
            for (mothers,p) in self.dependencies[var].items():
                if mothers.issubset(conjunction):
                    prob*=(p if val else 1-p)
        return prob

    def individualProb(self, var, boolean_value):
        # which is the ascendent variables of var?
        # try all possible conjunctions of values of ascendent variables
        # tip: list(itertools.product([True,False],repeat=n)) - combinations of n booleans
        # tip: list(zip(('a','b'),(True,False))) - [('a',True),('b',False)]
        all_ascendants = set(self.get_ascendants(var))
        
        # Generate all possible conjunctions of values of ascendant variables
        all_conjunctions = list(itertools.product([True, False], repeat=len(all_ascendants)))
        
        total_prob = 0.0
        for conjunction in all_conjunctions:
            conjunction_list = list(zip(all_ascendants, conjunction))
            conjunction_list.append((var, boolean_value))
            total_prob += self.jointProb(conjunction_list)
        
        return total_prob

    def get_ascendants(self, var):
        ascendants = set()
        mothers = list(self.dependencies[var].keys())[0]
        for (m,b) in mothers:
            ascendants.add(m)
            ascendants.update(self.get_ascendants(m))

        return ascendants
        
        # print(mothers)
        # if len(mothers) == 0:
        #     continue
        
        # # print(self.dependencies[var])
        # row = list(mothers)
        # # print(mothers)
        
        # for mother in row:
        #     ascendants.add(row)
        #     ascendants.update(self.get_ascendants(row))
        # return ascendants

# Footnote 1:
# Default arguments are evaluated on function definition,
# not on function evaluation.
# This creates surprising behaviour when the default argument is mutable.
# See:
# http://docs.python-guide.org/en/latest/writing/gotchas/#mutable-default-arguments

