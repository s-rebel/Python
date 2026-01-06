class D:pass
class E:pass
class F:pass
class B(D,E):pass
class C(D,F):pass
class A(B,C):pass
print(A.mro())#[<class '__main__.A'>, <class '__main__.B'>, <class '__main__.C'>, <class '__main__.D'>, <class '__main__.E'>, <class '__main__.F'>, <class 'object'>]
print(C.mro())#[<class '__main__.C'>, <class '__main__.D'>, <class '__main__.F'>, <class 'object'>]
print(B.mro())#[<class '__main__.B'>, <class '__main__.D'>, <class '__main__.E'>, <class 'object'>]
print(F.mro())#[<class '__main__.F'>, <class 'object'>]
print(E.mro())#[<class '__main__.E'>, <class 'object'>]
print(D.mro())#[<class '__main__.D'>, <class 'object'>]


