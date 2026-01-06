import timeit
t=timeit.timeit("""
name='astra'
salary=10000
age=26
gf='sunny'
s=(f'Hello,{name} your salary is {salary},age is {age} and gf {gf}')
""",number=10000)
print('Time taken:',t)
#Time taken: 0.013313199999999997
