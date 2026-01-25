st=input("Enter the string: ")
def unique_patt(st):
    p=set()
    q=[]
    for i in range(len(st)-2):
        sub=st[i:i+3]
        lower_sub=sub.lower()
        if len(set(lower_sub))==3:
            if lower_sub not in p:
                p.add(lower_sub)
                q.append(sub)
    return q

print(unique_patt(st))

def freq_map(st):
    freq={}
    for i in range(len(st)-2):
        sub=st[i:i+3]
        lower_sub=sub.lower()
        if len(set(lower_sub))==3:
            freq[lower_sub]=freq.get(lower_sub,0)+1
    return freq
print(freq_map(st))

def sus_patt(st):
    sus=set()
    for i in range(len(st)-2):
        sub=st[i:i+3]
        for j in sub[1]:
            if j.isalpha():
                continue
            else:
                sus.add(sub)
    return sus
print(sus_patt(st))
