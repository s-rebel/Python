import re
t=re.subn('\d','#','ab@71cde89')
print(type(t))
print(t)
print('The Result string is:',t[0])
print('The number of replacements:',t[1])