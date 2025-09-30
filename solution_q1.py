def main(input):
    with open(input, "rb") as f:
        data = f.read()
        data.split(",")
        M_LEFT, C_LEFT, M_RIGHT, C_RIGHT, Boat  = data[0], data[1], data[2], data[3], data[4]
    
    #call dfs function

def dfs(ML, CL, MR, CR, Boat):
    start = [ML, CL, MR, CR, Boat]
    fringe = start

    for next in fringe:
        fringe[0]
