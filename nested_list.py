def flat(l):
    res = []
    for x in l:
        if type(x) == list:
            res.append(flat)   
        elif x == list:         
            res.append(x)
        else:
            res = res + [x]     
    return res

print(flat([1, [2, [3, 4], 5], 6]))
