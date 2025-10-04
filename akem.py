def validator(state):
    leftm, leftc, rightm, rightc, boat_position = state
   

    for i in range(0,4):
        if state[i] < 0 or state[i] > 3:  #To check if the number of missionaries and cannibals are within the limit
            return False

    if (leftm > 0 and leftm < leftc) or (rightm > 0 and rightm < rightc):  #To check if the number of cannibals are more than missionaries on each bank
        return False
    
    return True






def child_nodes(parent_state):
    child_state = []
    leftm, leftc, rightm, rightc, boat_position = parent_state
    possible_moves = [(1,1), (1,0), (2,0), (0,1), (0,2)]  #Possible moves of the boat

    if boat_position == "L":
        steps = 0
        while steps < len(possible_moves):
            move_missionaries = possible_moves[steps][0]
            move_cannibals = possible_moves[steps][1]
            total_people = move_missionaries + move_cannibals

            if total_people >= 1 and total_people <= 2:     # at least 1 person and at most 2 persons at a time
                if leftm >= move_missionaries and leftc >= move_cannibals: # to avoid negative values
                    new_state = (leftm - move_missionaries,
                                leftc - move_cannibals,
                                rightm + move_missionaries,
                                rightc + move_cannibals,
                                "R")
                    check_state = validator(new_state)
                    if check_state:
                        child_state.append(new_state)
            steps += 1

    else:
        steps = 0
        while steps < len(possible_moves):
            move_missionaries = possible_moves[steps][0]
            move_cannibals = possible_moves[steps][1]
            total_people = move_missionaries + move_cannibals

            if total_people >= 1 and total_people <= 2:     # at least 1 person and at most 2 persons at a time
                if rightm >= move_missionaries and rightc >= move_cannibals: # to avoid negative values
                    new_state = (leftm + move_missionaries,
                                leftc + move_cannibals,
                                rightm - move_missionaries,
                                rightc - move_cannibals,
                                "L")
                    check_state = validator(new_state)
                    if check_state:
                        child_state.append(new_state)
            steps += 1
    return child_state
        



def parse(file_name):
    file_content = open(file_name, "r")
    content = file_content.readline()
    file_content.close()
    content = content.strip().split(",")  #Splitting the content by comma
    leftm = int(content[0])     #The position of each cannibals and missionaries
    leftc = int(content[1])     #left cannibals
    rightm = int(content[2])    #right missionaries
    rightc = int(content[3])    #right cannibals
    boat_position = content[4].strip()  #boat position

    starting_state = leftm, leftc, rightm, rightc, boat_position

    return starting_state

def DFS(start_state):
    fringe = []
    fringe.append(start_state)

    parents_node = {}
    parents_node[start_state] = None


    expansions = 0

    while len(fringe) > 0:
        current_state = fringe.pop()
        expansions += 1

        if current_state == (0, 0, 3, 3, 'R'):
            break

        child_state = child_nodes(current_state)

        child_count = len(child_state) - 1
        while child_count >= 0:
            child = child_state[child_count]
            if child not in parents_node:
                fringe.append(child)
                parents_node[child] = current_state
            child_count -= 1
    
    if current_state == (0, 0, 3, 3, 'R'):
        path = []
        while current_state is not None:
            path.append(current_state)
            current_state = parents_node[current_state]
            
        index = len(path) - 1
        output_path = []
        while index >= 0:
            output_path.append(path[index])
            index -= 1
        
        return output_path, expansions, len(output_path) - 1
    
def BFS(start_state):
    fringe = []
    fringe.append(start_state)

    parents_node = {}
    parents_node[start_state] = None


    expansions = 0

    while len(fringe) > 0:
        current_state = fringe.pop(0)
        expansions += 1

        if current_state == (0, 0, 3, 3, 'R'):
            break

        child_state = child_nodes(current_state)

        for child in child_state:
            if child not in parents_node:
                fringe.append(child)
                parents_node[child] = current_state
    
    if current_state == (0, 0, 3, 3, 'R'):
        path = []
        while current_state is not None:
            path.append(current_state)
            current_state = parents_node[current_state]
            
        index = len(path) - 1
        output_path = []
        while index >= 0:
            output_path.append(path[index])
            index -= 1
        
        return output_path, expansions, len(output_path) - 1
    


def main():
    starting_state = parse("input.txt")

    print("DFS")
    run_dfs = DFS(starting_state)
    print("Path: ", run_dfs[0])
    print("Number of expansions: ", run_dfs[1])
    print("Path Cost: ", run_dfs[2])
    print("\n\n")
    print("BFS")
    run_bfs = BFS(starting_state)
    print("Path: ", run_bfs[0])
    print("Number of expansions: ", run_bfs[1])
    print("Path Cost: ", run_bfs[2])
  


if __name__ == "__main__":
    main()