class A:
    value = 3

class B(A):
    value = 7

class C(B):
    pass

obj = C()
print(obj.value)