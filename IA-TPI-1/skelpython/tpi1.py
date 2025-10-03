#STUDENT NAME: Pedro Miguel Azevedo
#STUDENT NUMBER:

#DISCUSSED TPI-1 WITH: (names and numbers):

from functools import reduce
from tree_search import *
from strips import *
from blocksworld import *

class MyNode(SearchNode):

    def __init__(self,state,parent,cost=None,heuristic=None,action=None,arg6=None):
        super().__init__(state,parent)
        self.depth = parent.depth + 1 if parent != None else 0
        self.cost = cost
        self.heuristic = heuristic
        self.action = action
        
    def in_parent(self, newstate):
        if self.parent == None:
            return False
        
        if all(s in self.parent.state for s in newstate):
            return True
        
        return self.parent.in_parent(newstate)

class MyTree(SearchTree):

    def __init__(self,problem, strategy='breadth',improve=False):
        super().__init__(problem,strategy)
        self.open_nodes[0] = MyNode(state=problem.initial, 
                                    parent=None, 
                                    cost=0, 
                                    heuristic=problem.domain.heuristic(problem.initial, problem.goal), 
                                    action=0
        )
        self.num_solution = 0
        self.num_skipped = 0
        self.num_closed = 0
        self.improve = improve
    
    @property
    def num_open(self):
        return len(self.open_nodes)

    def astar_add_to_open(self,lnewnodes):
        """Add the new sorted nodes to the open queue"""
        self.open_nodes.extend(lnewnodes)
        self.open_nodes.sort(key=lambda node: (node.cost + node.heuristic, node.depth, str(node.state)))   

    def informeddepth_add_to_open(self,lnewnodes):
        """Add the new sorted nodes to the open queue, with the lowest depth"""
        lnewnodes.sort(key=lambda node: (node.cost + node.heuristic, str(node.state)))
        self.open_nodes[:0] = lnewnodes

    def search2(self):
        """Search method that uses informed search strategies"""
        while self.open_nodes != []:
            node = self.open_nodes.pop(0)
            
            # Check if the solution was reached
            if self.problem.goal_test(node.state):
                self.num_solution += 1
                
                if not self.improve:
                    self.solution = node
                    return self.get_path(node)
                
                # If searching for the best solution, check if the current solution is the best
                if not self.solution or (node.cost + node.heuristic) < self.solution.cost:
                    self.solution = node
                continue
                    
            # Check if the cost is higher or equal to the best solution found
            if self.improve and self.solution and (node.cost + node.heuristic) >= self.solution.cost:
                self.num_skipped += 1
                continue
            
            self.num_closed += 1
            
            lower_new_nodes = [] # List to store the new nodes
            for act in self.problem.domain.actions(node.state): 
                new_state = self.problem.domain.result(node.state,act)
                
                # Prevent the node from being twice in the same path
                if node.in_parent(new_state):
                    continue
                
                # Create the child node
                cost = node.cost + self.problem.domain.cost(node.state, act)
                new_node = MyNode(state=new_state, parent=node, cost=cost, heuristic=self.problem.domain.heuristic(new_state, self.problem.goal), action=act)
                lower_new_nodes.append(new_node)
            
            # Add the new nodes to the open list (according to the strategy)       
            self.add_to_open(lower_new_nodes)
        
        if self.solution:
            return self.get_path(self.solution)
        
        return None
 
    def check_admissible(self,node):
        """Check if the heuristic is admissible"""
        n = node.parent
        while n:
            if n.heuristic > node.cost - n.cost:
                return False
            n = n.parent
        return True
        
    def get_plan(self,node):
        """Get the plan from the root node to the given node"""
        plan = []
        while node.parent is not None:
            plan.append(node.action)  # Append action to the end
            node = node.parent
        return plan[::-1]  # Reverse the list to get the correct order


class MyBlocksWorld(STRIPS):

    def h1(self,state,goal,used_blocks):
        """Heuristic function that counts the number of predicates that are not in the goal state"""
        heuristic_value = 0
        for pred in goal:
            if isinstance(pred,Holds) or isinstance(pred, Free):
                continue
            if pred not in state:
                heuristic_value += 1

        return heuristic_value

    def h2(self,state,goal,used_blocks):
        """Heuristic function that counts patterns in the goal state that are not in the current state"""
        heuristic_value = 0
        
        for b in used_blocks:
            heuristic_temp = 0
            # 1. Is between two blocks
            for X in used_blocks:
                if X == b:
                    continue
                if On(b,X) in goal and not On(b,X) in state and Free(X) not in state:
                    heuristic_temp += 2 if Holds(X) not in state else 1
                elif On(X,b) in goal and not On(X,b) in state and Free(X) not in state:
                    heuristic_temp += 2 if Holds(X) not in state else 1
            
            if heuristic_temp == 4:
                heuristic_temp = 3 # Admissible heuristic
            
            heuristic_value += heuristic_temp
            
        return heuristic_value

    def h3(self,state,goal,used_blocks):
        """Heuristic function that calculates the approximation to the Manhattan distance"""
        heuristic_value = 0
        
        floors_in_goal = set(f.args[0] for f in goal if isinstance(f,Floor))
        floors_in_state = set(f.args[0] for f in state if isinstance(f,Floor))
        
        towers_in_goal = self.get_tower(goal,floors_in_goal)
        towers_in_state = self.get_tower(state,floors_in_state)
        
        # Calculate "Manhattan distance" by comparing the height and block order differences
        for goal_tower in towers_in_goal:
            goal_base = goal_tower[0]  # The base block of the tower in the goal
            corresponding_state_tower = None
            
            for t in towers_in_state:
                if t[0] == goal_base:
                    corresponding_state_tower = t
                    break
            
            if corresponding_state_tower:
                # Calculate the height difference between the goal and state towers
                height_diff = abs(len(goal_tower) - len(corresponding_state_tower))
                heuristic_value += height_diff  # Add the difference in height as moves

                # Add a move for each out-of-place block in the tower
                min_height = min(len(goal_tower), len(corresponding_state_tower))
                for i in range(min_height):
                    if goal_tower[i] != corresponding_state_tower[i]:
                        heuristic_value += 1  # Add one move per misaligned block

            else:
                # If there's no corresponding tower in the state, add moves for the entire goal tower
                heuristic_value += len(goal_tower)

        # Handle remaining towers in state that are not in goal
        for state_tower in towers_in_state:
            state_base = state_tower[0]
            if not any(goal_tower[0] == state_base for goal_tower in towers_in_goal):
                # Add 1 move per extra block in state towers that don't exist in the goal
                if len(state_tower) > 1:
                    heuristic_value += len(state_tower) - 1
            
        return heuristic_value
    
    def get_tower(self,state,floors):
        fg = floors.copy()
        towers = []
        while len(fg) > 0:
            floor = fg.pop()
            tower = [floor]
            while True:
                found = False
                for pred in state:
                    if isinstance(pred,On) and pred.args[1] == tower[-1]:
                        tower.append(pred.args[0])
                        found = True
                        break
                if not found:
                    break
            towers.append(tower)
        return towers
        
    def get_used_blocks(self,state,goal):
        used_blocks = set()
        for pred in goal:
            used_blocks.add(pred.args[0])
            if isinstance(pred,On):
                used_blocks.add(pred.args[1])
        return used_blocks

    def heuristic(self,state,goal):
        """Heuristic Function"""
        if self.satisfies(state,goal):
            return 0

        used_blocks = self.get_used_blocks(state,goal) # Get the blocks that are used in the goal state

        h1_result = self.h1(state, goal, used_blocks)
        h2_result = self.h2(state, goal, used_blocks)
        h3_result = self.h3(state, goal, used_blocks)
        return max(h1_result, h2_result, h3_result) # Max value from the different heuristics
    