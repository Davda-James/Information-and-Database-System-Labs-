from typing import List, Tuple
from itertools import combinations
import numpy as np
import pandas as pd
import os

TABLE_PATH= os.path.join(os.path.dirname(__file__),'table.csv')

def read_table(file_path : str):
    df=pd.read_csv(file_path)
    return df

def find_minimal_dep(df: pd.DataFrame):
    feats=df.columns.to_list()
    min_dep=[]
    for r in range(1,len(feats)):
        for determinant in combinations(feats,r):
            if len(determinant) == len(feats):
                continue

            determinant_set= frozenset(determinant)

            for dependent in feats:
                if dependent in determinant_set:
                    continue

                if is_functional_dep(df,determinant_set,dependent):

                    if is_minimal_dep(df,determinant_set,dependent):
                        min_dep.append((determinant_set,dependent))

    min_dep=remove_redundant_dep(df,min_dep)
    
    return min_dep


def is_functional_dep(df: pd.DataFrame, determinant_set: frozenset, dependent: str) -> bool:
    determinant_list = list(determinant_set)
    grouped=df.groupby(determinant_list)[dependent].nunique()

    return (grouped==1).all()


    
def is_minimal_dep(df: pd.DataFrame, determinant_set: frozenset, dependent: str) -> bool:
    if len(determinant_set) <= 1:
        return True
    
    for attr in determinant_set:
        
        reduced_determinant = frozenset(a for a in determinant_set if a != attr)
        if is_functional_dep(df, reduced_determinant, dependent):
            # Found a smaller determinant that determines the dependent
            return False
    
    # No smaller determinant determines the dependent, so this is minimal
    return True



def remove_redundant_dep(df: pd.DataFrame, dependencies: List[Tuple[frozenset[str], str]]) -> List[Tuple[frozenset[str], str]]:
    non_redundant = []
    
    # Sort dependencies by determinant size (ascending)
    sorted_deps = sorted(dependencies, key=lambda x: len(x[0]))
    
    for i, (determinant, dependent) in enumerate(sorted_deps):
        is_redundant = False
        
        # Check if this dependency can be derived from the set of non-redundant dependencies
        temp_deps = non_redundant.copy()
        temp_deps.extend(sorted_deps[:i])  # Add all previously processed dependencies
        
        # Implementation of transitivity check could be added here
        # This is a simplified approach
        
        if not is_redundant:
            non_redundant.append((determinant, dependent))
    
    return non_redundant

def format_dep(dependencies: List[Tuple[frozenset[str], str]]) -> List[str]:
    formatted = []
    for determinant, dependent in dependencies:
        determinant_str = ", ".join(sorted(determinant))
        formatted.append(f"{determinant_str} → {dependent}")
    return formatted

if __name__=="__main__":
    df=read_table(TABLE_PATH)
    dependencies = find_minimal_dep(df) 
    formatted_deps = format_dep(dependencies)
    print("\nMinimal Functional Dependencies:")
    for dep in formatted_deps:
        print(dep)



