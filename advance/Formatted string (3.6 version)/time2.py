import timeit
t=timeit.timeit("""
name='astra'
salary=10000
age=26
gf='sunny'
s=('Hello,{} your salary is {},age is {} and gf {}'.format(name,salary,age,gf))
""",number=10000)
print('Time taken:',t)
#Time taken: 0.02588810000000001
