import sys

def main():   
    input_file = "input.txt"

    with open(input_file, "r") as f:
        data = f.readline().strip().split(',')
        print(data)
        M_LEFT, C_LEFT, M_RIGHT, C_RIGHT, Boat  = int(data[0]), int(data[1]), int(data[2]), int(data[3]), data[4]
    
    #call dfs function
    init_state = [M_LEFT, C_LEFT, M_RIGHT, C_RIGHT, Boat]
    goal_state = [0,0,3,3,'R']
    dfs(init_state, goal_state)
    bfs(init_state, goal_state)


def generate_children(state):
    moves = [(1,0), (2,0), (0,1), (0,2), (1,1)]
    children = []

    for move in moves:
        m, c = move[0], move[1]
        if state[4] == 'L':
            new_state = [state[0] - m, state[1] - c, state[2] + m, state[3] + c, 'R']
        else:
            new_state = [state[0] + m, state[1] + c, state[2] - m, state[3] - c, 'L']

        valid = True
        
        for i in range(3):
            if new_state[i] < 0 or new_state[i] > 3:
                valid = False

        # Left bank check
        if new_state[0] > 0 and new_state[0] < new_state[1]:
            valid = False
        # Right bank check
        if new_state[2] > 0 and new_state[2] < new_state[3]:
            valid = False

        if valid:
            children.append(new_state)
        
    return children
        

def dfs(init_state, goal_state):
    fringe = [(init_state, [init_state])]
    visited = []
    expansions = 0

    while fringe:
        curr, path = fringe.pop()
        
        if curr in visited:
            continue
        
        visited.append(curr)

        if curr == goal_state:
            print("The solution of Q1.1.a (DFS) is:")
            print("Solution Path = ", path)
            print("Total cost = ", len(path) - 1)
            print("Number of node expansions = ", expansions)
            return
        
        expansions += 1
        children = generate_children(curr)
        for child in children:
            if child not in visited:
                fringe.append((child, path + [child]))

def bfs(init_state, goal_state):
    fringe = [(init_state, [init_state])]
    visited = []
    expansions = 0

    while fringe:
        curr, path = fringe.pop(0)
        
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
