d=dict([(101,'a'),{202,'b'},[303,'c']])
print(d)
print(len(d))
print(d.get(101))
print(d.get(100))#default None
print(d.get(100,"Yup"))#default value-Yup
