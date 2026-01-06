#Function Argument Unpacking
def wish(x,y,z):
	print(x,y,z)
tuple_vec=1,2,3
dict_vec={'x':1,'y':2,'z':3}
wish(*tuple_vec)
wish(**dict_vec)
