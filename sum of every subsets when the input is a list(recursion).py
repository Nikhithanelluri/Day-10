def subsets(s, i, total):
    if i == len(s):
        r.append(total)
        return
    subsets(s, i + 1, total + s[i])
    subsets(s, i + 1, total)

s = [1, 2, 3]
r = []

subsets(s, 0, 0)

print(r)
