
def f(s,t):
    if (len(s)==0):
        r.append(''.join(t))
        return
    t1=t.copy()
    t2=t.copy()
    t1.append(s[0])
    s=s[1:]
    f(s,t1)
    f(s,t2)
    return
s='abc'
r=[]
t=[]
f(s,t)
print(r)
