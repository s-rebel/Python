x=int(input("Enter the digit to convert into word between 0-99:"))
output=''

l=['','ONE','TWO','THREE','FOUR','FIVE','SIX','SEVEN','EIGHT','NINE','TEN','ELEVEN','TWELVE','THIRTEEN','FOURTEEN','FIFTEEN','SIXTEEN','NINETEEN']
m=['','','TWENTY','THIRTY','FOURTY','FIFTY','SIXTY','SEVENTY','EIGHTY','NINETY']

if x==0:
    output='ZERO'
elif x<=19:
    output=l[x]
elif x<=99:
    output=m[x//10]+" "+l[x%10]
else:
    output="Plz enter valid number"
print(output)

