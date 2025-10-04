import sys

def main():   
    input_file = "input.txt"

    with open(input_file, "r") as f: #read input file
        data = f.readline().strip().split(',')
        M_LEFT, C_LEFT, M_RIGHT, C_RIGHT, Boat  = int(data[0]), int(data[1]), int(data[2]), int(data[3]), data[4]
    
    init_state = [M_LEFT, C_LEFT, M_RIGHT, C_RIGHT, Boat] #set init state
    goal_state = [0,0,3,3,'R'] #set goal state
    dfs(init_state, goal_state) #run dfs
    bfs(init_state, goal_state) #run bfs


def generate_children(state):
    moves = [(1,1), (2,0), (1,0), (0,2), (0,1)] #specify all possible moves
    children = []

    for move in moves: #for every possible moves
        m, c = move[0], move[1]
        if state[4] == 'L': #if the boat is moving right or left
            new_state = [state[0] - m, state[1] - c, state[2] + m, state[3] + c, 'R']
        else:
            new_state = [state[0] + m, state[1] + c, state[2] - m, state[3] - c, 'L']

        valid = True 
        
        for i in range(4):
            if new_state[i] < 0 or new_state[i] > 3: #check if number of m and c are valid (between 0 and 3)
                valid = False

        #left bank check
        if new_state[0] > 0 and new_state[0] < new_state[1]: #chech if number of c is not more than m
            valid = False
        #right bank check
        if new_state[2] > 0 and new_state[2] < new_state[3]:
            valid = False

        if valid:
            children.append(new_state) #add child to valid children
        
    return children
        

def dfs(init_state, goal_state):
    fringe = [(init_state, [init_state])] #store current state and path taken
    visited = [] #store all visited nodes
    expansions = 0 

    while fringe:
        curr, path = fringe.pop() #pop the last element (LIFO)
        
        if curr in visited: #repeat loop
            continue
        
        visited.append(curr)

        if curr == goal_state:
            print("The solution of Q1.1.a (DFS) is:")
            print("Solution Path = ", path)
            print("Total cost = ", len(path) - 1)
            print("Number of node expansions = ", expansions)
            return
        
        expansions += 1 #increment expansions before an expansion
        children = generate_children(curr)
        for child in children:
            if child not in visited:
                fringe.append((child, path + [child]))

def bfs(init_state, goal_state):
    fringe = [(init_state, [init_state])] #store current state and path taken
    visited = [] #store all visited nodes
    expansions = 0

    while fringe:
        curr, path = fringe.pop(0) #pop the first element (FIFO)
        
        if curr in visited:
            continue
        
        visited.append(curr)

        if curr == goal_state:
            print("The solution of Q1.1.b (BFS) is:")
            print("Solution Path = ", path)
            print("Total cost = ", len(path) - 1)
            print("Number of node expansions = ", expansions)
            return
        
        expansions += 1
        children = generate_children(curr)
        for child in children:
            if child not in visited:
                fringe.append((child, path + [child]))



if __name__ == "__main__":
    main()
