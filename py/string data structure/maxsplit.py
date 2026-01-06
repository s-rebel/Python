line = "Rubber duck|5|10"
item_name, the_rest = line.split("|", maxsplit=1)
print(item_name)
print(the_rest)

# Rubber duck
# 5|10

#  line = "Rubber duck|5|10".split("|",maxsplit=1)
# >>> line
# ['Rubber duck', '5|10']
# >>> line = "Rubber duck|5|10".split("|",maxsplit=2)
# >>> line
# ['Rubber duck', '5', '10']
# >>> line = "Rubber duck|5|10".split("|",maxsplit=3)
# >>> line
# ['Rubber duck', '5', '10']
