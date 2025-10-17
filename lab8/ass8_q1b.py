import pandas as pd
from typing import List, Tuple, FrozenSet
from ass8_q1a import read_table,find_minimal_dep
from ass8_q1a import TABLE_PATH

def decompose_to_3nf(dependencies: List[Tuple[FrozenSet[str], str]]) -> List[set]:
    relations = []

    # Step 1: Create a relation for each functional dependency
    for lhs, rhs in dependencies:
        relation = set(lhs)
        relation.add(rhs)
        if relation not in relations:
            relations.append(relation)

    # Step 2: Ensure at least one relation contains a candidate key
    all_lhs = [lhs for lhs, _ in dependencies]
    candidate_key = set.intersection(*(set(lhs) for lhs in all_lhs)) if all_lhs else set()

    if not any(candidate_key.issubset(relation) for relation in relations):
        relations.append(candidate_key)

    return relations

def print_relations(relations: List[set]):
    print("3NF Decomposition into Relations:")
    for i, relation in enumerate(relations, 1):
        print(f"R{i}({', '.join(sorted(relation))})")

if __name__ == "__main__":
    minimal_dependencies=find_minimal_dep(read_table(TABLE_PATH))
    relations = decompose_to_3nf(minimal_dependencies)
    print_relations(relations)
