def dfs_n_queens(n):
    if n < 1:
        return []
    result = []
    visited = []
    def helper(n,row):
        if row == n:
                result.append(list(visited)) #saves solution and continues the rest of the recursions
                return 
        for i in range(n):
            if i not in visited: #checks column, row auto checks 
                is_safe = True
                for placed_row in range(len(visited)): 
                    placed_col = visited[placed_row] 
                    if abs(row - placed_row) == abs(i - placed_col): #abs = abselute value meaning no negative checking diagonal
                        is_safe = False
                if is_safe:
                    visited.append(i)
                    helper(n, row + 1)#when solution found it exit the specific recursion call row ==n
                    visited.pop() #even after solution it still pops it to try the other posibilities because its already saved in result
    
    helper(n,0)
    return result
    
    #plan: the recursion will have n-1, helper function? maybe current row- placed row = current column - placed column


print(dfs_n_queens(4))
