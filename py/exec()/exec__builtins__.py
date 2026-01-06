code = """print(__builtins__)
			"""
exec(code,{})

#In this example, you’ve provided an empty dictionary to the globals argument. Note that exec() still has access to the built-in namespace because this namespace is automatically inserted into the provided dictionary under the __builtins__ key.