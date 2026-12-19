"""Run with Python 3.10 or newer. All operations use finite sets and integers."""
from itertools import product
from functools import lru_cache


def words(n):
    for letters in product("ab", repeat=n):
        yield "".join(letters)


def resets(machine, word, states=None):
    if states is None:
        states = range(len(machine["a"]))
    for c in word:
        states = {machine[c][i] for i in states}
    return len(states) == 1


def shortest(test, bound):
    for n in range(bound+1):
        row = [w for w in words(n) if test(w)]
        if row:
            return row
    raise ValueError("No witness within the bound")


A = dict(a=(0,0,1), b=(1,2,0))
B = dict(a=(1,1,2,0), b=(0,2,3,0))
for n in range(6):
    left = [w for w in words(n) if resets(A,w)]
    right = [w for w in words(n) if resets(B,w)]
    both = sorted(set(left) & set(right))
    print(n, left, right, both)
    if n == 4:
        assert both == ["bbaa"]
assert shortest(lambda w: resets(A,w),2) == ["aa"]
assert shortest(lambda w: resets(B,w),3) == ["bbb"]
assert shortest(lambda w: resets(A,w) and resets(B,w),4) == ["bbaa"]
assert shortest(lambda w: resets(B,w,{1,2}),3) == ["bbb"]
assert shortest(lambda w: resets(A,w,{0,1,2}),2) == ["aa"]


@lru_cache(None)
def machine(patterns):
    if "" in patterns:
        return dict(a=(0,),b=(0,))
    prefixes = sorted({w[:i] for w in patterns for i in range(len(w))}, key=len)
    sink = len(prefixes)
    def advance(word):
        if word.endswith(patterns):
            return sink
        return max(i for i,v in enumerate(prefixes) if word.endswith(v))
    return {c: tuple(advance(p+c) for p in prefixes)+(sink,) for c in "ab"}


def profile(A,B,bound):
    # Compute attainable full-set images together with the first time each
    # coordinate reached a singleton. Equal triples of data can be merged.
    layer = {(frozenset(range(len(A["a"]))),frozenset(range(len(B["a"]))),None,None)}
    hits = set()
    for n in range(bound+1):
        nxt = set()
        for S,T,i,j in layer:
            if i is None and len(S)==1:
                i = n
            if j is None and len(T)==1:
                j = n
            if i is not None and j is not None:
                hits.add((i,j,n))
                continue
            if n < bound:
                for c in "ab":
                    nxt.add((frozenset(A[c][q] for q in S),frozenset(B[c][q] for q in T),i,j))
        layer = nxt
    r,s,m = map(min,zip(*hits))
    return r,s,m,min(n for i,j,n in hits if i==r),min(n for i,j,n in hits if j==s)


assert profile(A,B,5)==(2,3,4,5,5)
count = 0
for r,s in product(range(7), repeat=2):
    for m in range(max(r,s),r+s+1):
        for x in range(m,(m if m==r else r+s)+1):
            for y in range(m,(m if m==s else r+s)+1):
                common = ("a"*r+"b"*(x-r),"b"*s+"a"*(y-s))
                if m>max(r,s):
                    common += ("a"+"b"*(m-1),)
                left = machine(("a"*r,)+common)
                right = machine(("b"*s,)+common)
                actual = profile(left,right,r+s)
                assert actual == (r,s,m,x,y), (actual,r,s,m,x,y)
                count += 1
print("Binary profiles checked for 0 <= r,s <= 6:",count)

assert count == 679


def check_mealy(patterns):
    # Partition by continuation languages, starting from acceptance.
    M = machine(patterns)
    sink = len(M["a"])-1
    states = range(sink+1)
    classes = [int(i == sink) for i in states]
    while True:
        ids = {}
        nxt = []
        for i in states:
            key = (classes[i], classes[M["a"][i]], classes[M["b"][i]])
            nxt.append(ids.setdefault(key,len(ids)))
        if classes == nxt:
            break
        classes = nxt
    Q = set(classes)
    end = classes[sink]
    def run(i,w):
        out = []
        for c in w:
            j = classes[M[c][classes.index(i)]]
            out.append(i != end and j == end)
            i = j
        return i,tuple(out)
    traces = {i:[] for i in Q}
    for n in range(9):
        for w in words(n):
            pairs = set()
            for i in Q:
                j,out = run(i,w)
                traces[i].append(out)
                pairs.add((j,out))
            homing = len(pairs) == len({o for j,o in pairs})
            assert homing == any(p in w for p in patterns)
    assert len({tuple(v) for v in traces.values()}) == len(Q)


for patterns in [("",),("aa","bbb"),("aa","abbb","bbbaa"),("bbb","abbb","aabbb")]:
    check_mealy(patterns)
print("Four reduced machines: all state pairs distinguished, homing checked through length eight.")
