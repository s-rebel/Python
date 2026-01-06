import timeit
t=timeit.timeit("""
name='astra'
salary=10000
age=26
gf='sunny'
s=('Hello,%s your salary is %d,age is %i and gf %s' %(name,salary,age,gf))
""",number=10000)
print('Time taken:',t)
#Time taken: 0.021679600000000007
