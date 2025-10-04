def main():   
    input_file = "input.txt"

    with open(input_file, "r") as f:
        data = f.readline().strip().split(',')
        M_LEFT, C_LEFT, M_RIGHT, C_RIGHT, Boat  = int(data[0]), int(data[1]), int(data[2]), int(data[3]), data[4]
    
    init_state = (M_LEFT, C_LEFT, M_RIGHT, C_RIGHT, Boat)
    goal_state = (0,0,3,3,'R')
    usc(init_state, goal_state, 'A')
    usc(init_state, goal_state, 'B')

def generate_children(state, model):
    moves = [(1,1), (2,0), (1,0), (0,2), (0,1)]
    children = []

    for move in moves:
        m, c = move[0], move[1]
        if state[4] == 'L':
            new_state = [state[0] - m, state[1] - c, state[2] + m, state[3] + c, 'R']  
        else:
            new_state = [state[0] + m, state[1] + c, state[2] - m, state[3] - c, 'L']

        if model == "A": #check the model to count the cost accordingly
            cost = 2*m + c
        else:
            if state[4] == 'R':
                cost = 1
            else:
                cost = 2

        valid = True
        
        for i in range(4):
            if new_state[i] < 0 or new_state[i] > 3:
                valid = False

        #left bank check
        if new_state[0] > 0 and new_state[0] < new_state[1]:
            valid = False
        #right bank check
        if new_state[2] > 0 and new_state[2] < new_state[3]:
            valid = False

        if valid:
            children.append((tuple(new_state), cost))
        
    return children

def usc(init_state, goal_state, model):
    fringe = [(init_state, [init_state], 0)] #store current state, path taken and cost taken
    dist = {init_state: 0} #shortest distance from each state to the init_state
    expansions = 0

    while fringe:
        fringe.sort(key=lambda x: x[2]) #sort the fringe by cost
        curr, path, cost = fringe.pop(0) #pop the smallest cost state

        if curr == goal_state:
            print("The solution of Q2.1 (UCS cost model A) is:") if model == "A" else print("The solution of Q2.1 (UCS cost model B) is:")
            print("Solution Path = ", path)
            print("Total cost = ", cost)
            print("Number of node expansions = ", expansions)
            return
        
        expansions += 1
        children = generate_children(curr, model)
        for child, step_cost in children:
            new_cost = cost + step_cost #calculate the new cost (overall cost taken by current state from init state)
            if child not in dist or new_cost < dist[child]: #check if child is new or new cost is lower than the stored cost (found a new cheaper route)
                dist[child] = new_cost #update distance
                fringe.append((child, path + [child], new_cost))

if __name__ == "__main__":
    main()