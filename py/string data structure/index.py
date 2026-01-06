s=input('Enter the main string:')
sub=input('Enter the sub string:')
try:
    n=s.index(sub)
except ValueError:
    print('String not found')
else:
    print('String found')
