class A:pass
class B(A):pass
class C(A):pass
class D(B,C):pass
#MRO of Objects
print(A.mro())#[<class '__main__.A'>, <class 'object'>]
print(B.mro())#[<class '__main__.B'>, <class '__main__.A'>, <class 'object'>]
print(C.mro())#[<class '__main__.C'>, <class '__main__.A'>, <class 'object'>]
print(D.mro())#[<class '__main__.D'>, <class '__main__.B'>, <class '__main__.C'>, <class '__main__.A'>, <class 'object'>]