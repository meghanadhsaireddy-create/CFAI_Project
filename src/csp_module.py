variables = ['A', 'B', 'C']

domains = {
    'A': [1,2,3],
    'B': [1,2,3],
    'C': [1,2,3]
}

def is_valid(assignment, var, value):

    for neighbor in assignment:
        if assignment[neighbor] == value:
            return False

    return True

def backtracking(assignment={}):

    if len(assignment) == len(variables):
        return assignment

    unassigned = [v for v in variables if v not in assignment][0]

    for value in domains[unassigned]:

        if is_valid(assignment, unassigned, value):

            assignment[unassigned] = value

            result = backtracking(assignment)

            if result:
                return result

            del assignment[unassigned]

    return None