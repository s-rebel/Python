with open('hello.py','r',encoding='utf-8') as f:
	code=f.read()

exec(code)

m1()
