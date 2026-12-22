def f(s,t):
    if (len(s)==0):
        r.append(t.copy())
        return
    t1=t.copy()
    t2=t.copy()
    t1.append(s[0])
    s=s[1:]
    f(s,t1)
    f(s,t2)
    return
s=[1,2,3]
r=[]
t=[]
f(s,t)
print(r)
