R = {'A', 'B', 'C', 'D','E'}

F = {'A': {'B'},'B': {'C'},'C': {'D'}}

def closure(attr, FD):
    ans = set(attr)
    while True:
        newans = ans
        for key, val in FD.items():
            if (set(key).issubset(ans)):
                for i in val:
                    ans.add(i)
        if (newans==ans):
            break
        else:
            ans = newans
            
    return ans


def F_dagger(A, FD):
    ans = dict()
    for attr in A:
        attr_closure = closure(attr, FD)
        for key, val in FD.items():
            if (set(key).issubset(attr_closure)):
                if attr not in ans:
                    ans[attr] = set()
                ans[attr].update(val)
    
    return ans


print(closure('A', F))
print(F_dagger(R, F))