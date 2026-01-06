class A:pass
class B:pass
class C:pass
class X(A,B):pass
class Y(B,C):pass
class P(X,Y,C):pass
print(A.mro())#[<class '__main__.A'>, <class 'object'>]
print(B.mro())#[<class '__main__.B'>, <class 'object'>]
print(C.mro())#[<class '__main__.C'>, <class 'object'>]
print(X.mro())#[<class '__main__.X'>, <class '__main__.A'>, <class '__main__.B'>, <class 'object'>]
print(Y.mro())#[<class '__main__.Y'>, <class '__main__.B'>, <class '__main__.C'>, <class 'object'>]
print(P.mro())#[<class '__main__.P'>, <class '__main__.X'>, <class '__main__.A'>, <class '__main__.Y'>, <class '__main__.B'>, <class '__main__.C'>, <class 'object'>]





