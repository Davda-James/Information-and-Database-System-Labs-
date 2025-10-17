from typing import List, Set, Tuple
from ass8_q1a import read_table,find_minimal_dep,TABLE_PATH
from ass8_q1b import decompose_to_3nf,print_relations




def apply_fd_to_table(table: List[List[str]], fds: List[Tuple[Set[str], str]], all_attributes: Set[str]) -> List[List[str]]:
    """
    Apply functional dependencies to the table to propagate values.
    """
    # Iterate over each functional dependency
    for lhs, rhs in fds:
        # Find the index of the column corresponding to the RHS attribute
        rhs_index = list(all_attributes).index(rhs)
        
        # Apply the FD to update the table
        for i in range(len(table)):
            for j in range(len(table)):
                if table[i][rhs_index] == 'bij':  # If the current column has no value, check for update
                    # Check if the LHS matches in any row
                    lhs_indices = [list(all_attributes).index(attr) for attr in lhs]
                    if all(table[i][idx] == table[j][idx] for idx in lhs_indices):  # Matching LHS
                        table[i][rhs_index] = table[j][rhs_index]  # Propagate value
                
    return table

def check_lossless_decomposition(decomposed_relations: List[Set[str]], fds: List[Tuple[Set[str], str]], all_attributes: Set[str]) -> bool:
    """
    Check if the decomposition is lossless based on the algorithm described.
    """
    # Step 1: Create a table with all attributes and rows for each relation
    table = []
    
    # Populate the table with the attributes
    for relation in decomposed_relations:
        row = ['bij'] * len(all_attributes)  # Start with 'bij' for each attribute
        for attr in relation:
            idx = list(all_attributes).index(attr)
            row[idx] = 'aj'  # Set to 'aj' for attributes in the relation
        table.append(row)
    
    # Step 2: Apply functional dependencies to the table
    table = apply_fd_to_table(table, fds, all_attributes)
    
    # Step 3: Check if any row has all values as 'aj'
    for row in table:
        if all(val == 'aj' for val in row):
            return True
    
    return False

if __name__ == "__main__":
    # Define the functional dependencies for your relation
    df=read_table(TABLE_PATH)
    fds=find_minimal_dep(df)

    relations = decompose_to_3nf(fds)
    # print_relations(relations)

    # Check if the decomposition is lossless
    if check_lossless_decomposition(relations, fds, df.columns):
        print("\nThe decomposition is lossless.")
    else:
        print("\nThe decomposition is not lossless.")
