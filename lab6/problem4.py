
# Function to compute closure of a given attribute set
def compute_closure(attributes, fds):
    closure = set(attributes)
    changed = True

    while changed:
        changed = False
        for left, right in fds.items():
            if set(left).issubset(closure) and not set(right).issubset(closure):
                closure.update(right)
                changed = True
    return closure

# Algorithm 1: Compute projection of FDs on a given relation
def project_fds(relation, fds):
    projected_fds = {}

    for left, right in fds.items():
        # Check if X ∪ Y is contained in the relation
        if set(left).union(set(right)).issubset(set(relation)):
            projected_fds[left] = right

    return projected_fds

# Algorithm 1: Check if decomposition preserves dependencies
def is_dependency_preserved_algo1(relations, fds):
    projected_fds_union = {}

    # Compute FDs projected onto each relation
    for relation in relations:
        projected_fds = project_fds(relation, fds)
        projected_fds_union.update(projected_fds)

    # Compute closure of projected FDs and compare with original FDs
    for left, right in fds.items():
        closure = compute_closure(left, projected_fds_union)
        if not set(right).issubset(closure):
            return False  # Dependency not preserved

    return True

# Algorithm 2: Dependency Preservation via Iterative Expansion
def is_dependency_preserved_algo2(relations, fds):
    for left, right in fds.items():
        result = set(left)
        changed = True

        while changed:
            changed = False
            for relation in relations:
                t = compute_closure(result.intersection(relation), fds).intersection(relation)
                new_result = result.union(t)
                if new_result != result:
                    result = new_result
                    changed = True

        # If result does not contain all attributes in right-hand side, dependency is not preserved
        if not set(right).issubset(result):
            return False

    return True

# Example Usage
if __name__ == "__main__":
    R = 'ABCDEFGHIJ'

    # Given Functional Dependencies
    F = {
        'AB': 'C',
        'A': 'DE',
        'B': 'F',
        'F': 'GH',
        'D': 'IJ'
    }

    # Decomposition 1
    decomposition1 = ['ABC', 'ADE', 'BF', 'FGH', 'DIJ']
    print("Decomposition 1 - Dependency Preservation:")
    print("Algo 1:", is_dependency_preserved_algo1(decomposition1, F))
    print("Algo 2:", is_dependency_preserved_algo2(decomposition1, F))
    print()

    # Decomposition 2
    decomposition2 = ['ABCD', 'DE', 'BF', 'FGH', 'DIJ']
    print("Decomposition 2 - Dependency Preservation:")
    print("Algo 1:", is_dependency_preserved_algo1(decomposition2, F))
    print("Algo 2:", is_dependency_preserved_algo2(decomposition2, F))
