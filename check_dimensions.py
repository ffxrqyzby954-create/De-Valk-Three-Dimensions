"""Exact tests for the oscillating run probabilities. Python 3 and SymPy."""
import sympy as sp
from fractions import Fraction as F

if not __debug__:
    raise ValueError('Use ordinary Python without -O.')


def runs(d,L):
    co=1/(4*d)-F(1,2)
    c=(1/d-2)/(1-co)
    a,b=F(1),co
    for n in range(L):
        yield d**(n+1)*(2+c*(1-b))
        a,b=b,2*co*b-a


# With u:v=2:1 the two congruences have a common denominator ten.
def letter(X,bit):
    x,y,z=X
    a,b,c=4*x-4*y+z,4*x-z,4*x+4*y+z
    return (a,b,c) if bit else (c,-b,a)


def pair(X):
    return 8*X[0]+2*X[2]


d=F(2,5)
X=1,0,1
for n,p in enumerate(runs(d,257)):
    assert F(pair(X),10**(n+1))==p
    X=letter(X,1)
words={'':(1,0,1)}
prob={'':F(1)}
for n in range(1,14):
    words={str(b)+w:letter(X,b) for w,X in words.items() for b in [0,1]}
    for w,X in words.items():
        prob[w]=F(pair(X),10**(n+1))
        assert F(1,5)*prob[w[1:]]<=prob[w]<=F(4,5)*prob[w[1:]]
        assert X[0]>0 and X[0]*X[2]>X[1]**2
for w,p in prob.items():
    assert p==prob[w[::-1]]
    if len(w)<13:
        for j in range(len(w)+1):
            a,b=w[:j],w[j:]
            assert prob[a+'0'+b]+prob[a+'1'+b]==prob[a]*prob[b]


def matrix(p,s):
    return sp.Matrix(s,s,lambda i,j:p[i+j])


for d in (F(1,3),F(2,5),F(499,1000)):
    for m in range(3,14):
        weights=[F(j,10000) for j in range(1,m-2)]
        q=1-sum(weights)
        a=[F(1)]+[p*q**(n+1) for n,p in enumerate(runs(d,2*m+1))]
        for weight in weights:
            out=[a[0]]
            for i in range(1,len(a)):
                out.append(a[i]+weight*(out[-1]+a[i-1])/2)
            a=out
        assert a[1]==1 and a[2]==F(1,2)
        assert matrix(a[1:],m).det(method='domain-ge')!=0
        assert matrix(a[1:],m+1).det(method='domain-ge')==0
print('PASS: 257 runs, 16382 nonempty words, 66 exact determinants for dimensions 3..13.')
