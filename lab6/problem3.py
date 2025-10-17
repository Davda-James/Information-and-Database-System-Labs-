
def solve(start: str,fd : dict) -> set:
    closure=set([start])
    changed=True
    while changed:
        changed=False
        for ls,rs in fd.items():
            if set(ls).issubset(closure) and not set(rs).issubset(closure):
                closure.update(rs)
                changed=True
    return closure

if __name__=="__main__":
    fd={'A':{'B'}, 'B':{'C'}, 'C':{'D'}}
    closureA = solve('A',fd)
    closureB = solve('E',fd)
    print(f"closure of A is {closureA}")
    print(f"closure of E is {closureB}")




