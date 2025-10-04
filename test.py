import math

def main():   
    input_file = "input.txt"

    with open(input_file, "r") as f:
        data = f.readline().strip().split(',')
        M_LEFT, C_LEFT, M_RIGHT, C_RIGHT, Boat  = int(data[0]), int(data[1]), int(data[2]), int(data[3]), data[4]
    
    #call dfs function
    init_state = (M_LEFT, C_LEFT, M_RIGHT, C_RIGHT, Boat)
    goal_state = (0,0,3,3,'R')
    heuristic(init_state, goal_state, 'A')
    heuristic(init_state, goal_state, 'B')
    heuristic(init_state, goal_state, 'C')

def true_cost(state, goal):
    # literally run UCS from this state to the goal
    # return the minimal cost
    fringe = [(tuple(state), 0)]
    dist = {tuple(state): 0}

    while fringe:
        fringe.sort(key=lambda x: x[1])
        curr, cost = fringe.pop(0)

        if curr == goal:
            return cost

        children = generate_children(curr, 'A')
        for child, step_cost in children:
            new_cost = cost + step_cost
            if child not in dist or new_cost < dist[child]:
                dist[child] = new_cost
                fringe.append((child, new_cost))

    return float("inf")  # if no path

def generate_children(state, model):
    moves = [(1,1), (2,0), (1,0), (0,2), (0,1)]
    children = []
    goal_state = (0,0,3,3,'R')

    for move in moves:
        m, c = move[0], move[1]
        if state[4] == 'L':
            new_state = [state[0] - m, state[1] - c, state[2] + m, state[3] + c, 'R']
        else:
            new_state = [state[0] + m, state[1] + c, state[2] - m, state[3] - c, 'L']

        cost = 2*m + c #same cost for both heuristic model

        if model == "A": #check the model
            h = 2*new_state[0] + new_state[1]
        elif model == "B":
            h = math.ceil((2*new_state[0] + new_state[1]) / 3)
        else: #tighter heuristic function
            h = true_cost(new_state, goal_state)

        valid = True
        
        for i in range(4):
            if new_state[i] < 0 or new_state[i] > 3:
                valid = False

        # Left bank check
        if new_state[0] > 0 and new_state[0] < new_state[1]:
            valid = False
        # Right bank check
        if new_state[2] > 0 and new_state[2] < new_state[3]:
            valid = False

        if valid:
            children.append((tuple(new_state), cost, h))
        
    return children

def heuristic(init_state, goal_state, model):
    h_init = 2*init_state[0] + init_state[1] #calculate the initial heuristic value
    fringe = [(init_state, [init_state], 0, h_init)] #store current state, path taken, cost taken, and f(n)
    dist = {init_state: 0} #shortest distance from each state to the init_state
    expansions = 0

    while fringe:
        fringe.sort(key=lambda x: x[3]) #sort the fringe based on f(n) value (cost taken + heuristic value)
        curr, path, cost, f = fringe.pop(0)

        if curr == goal_state:
            if model == 'A':
                print("The solution of Q3.1 (Heuristic 1) is:")  
            elif model == 'B':
                print("The solution of Q3.1 (Heuristic 2) is:") 
            else:
                print("The solution of Q3.2 (Tighter Heuristic) is:")
            print("Solution Path = ", path)
            print("Total cost = ", cost)
            print("Number of node expansions = ", expansions, "\n")
            return
        
        expansions += 1
        children = generate_children(curr, model)
        for child, step_cost, h in children:
            new_cost = cost + step_cost
            new_f = new_cost + h #calculate f(n)
            if child not in dist or new_cost < dist[child]:
                dist[child] = new_cost
                fringe.append((child, path + [child], new_cost, new_f))

if __name__ == "__main__":
    main()