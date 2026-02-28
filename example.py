# 0.a.
inputList = [5, 4, 3, 2, 1]
# 1.a.
def one_input(a_list):
    for item in a_list:
       print(item)
# 1.b.
one_input(inputList)
# 2.a.
range1 = range(10)
# 2.b.
range2 = range(4, 8)
# 2.c.
range3 = range(5, 21, 5)
# 3.a.
def range_return(the_range):
    return the_range
# 3.b
print(range_return(range1))
# 4.a
def range_iterator(a_range):
    for element in range(0, len(a_range)):
        print(a_range[element])
# 4.b
range_iterator(range2)
# 5.a.
def range_modifier(modified):
    for items in range(0, len(modified)):
        modified[items] += 3
        print(modified)
# 5.b.
range_modifier(inputList)
# 6.a.
def two_inputs(list1, list2):
    print(list1, list2)
# 6.b.
two_inputs(inputList, range3)
# 7.a.
all_strings = [["apple", "pear"], ["broccoli", "carrots", "corn"], ["pork", "beef"]]
# 7.b.
def concatenator(list_of_strings):
    new_list = []
    for index in range(0, len(list_of_strings)):
        for strings in list_of_strings[index]:
            new_list.append(strings)
            print(new_list)
# 7.c
concatenator(all_strings)