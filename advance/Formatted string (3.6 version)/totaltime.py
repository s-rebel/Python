import timeit
t=timeit.timeit("""
name='astra'
salary=10000
age=26
gf='sunny'
s=('Hello,%s your salary is %d,age is %i and gf %s' %(name,salary,age,gf))
""",number=1000000)
print('Time taken by % string:',t)

t=timeit.timeit("""
name='astra'
salary=10000
age=26
gf='sunny'
s=('Hello,{} your salary is {},age is {} and gf {}'.format(name,salary,age,gf))
""",number=1000000)
print('Time taken by str.format():',t)


t=timeit.timeit("""
name='astra'
salary=10000
age=26
gf='sunny'
s=(f'Hello,{name} your salary is {salary},age is {age} and gf {gf}')
""",number=1000000)
print('Time taken by f-strings:',t)

#Time taken by % string: 2.141689
#Time taken by str.format(): 2.5947265999999996
#Time taken by f-strings: 1.5181234000000003
