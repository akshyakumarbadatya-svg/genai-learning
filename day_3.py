# ! list

numeric_value = [12,239,12,129]

# print(numeric_value[2:])
#? updating the values 
# numeric_value[2] = "Rajj"
# print(numeric_value)

# ! built_in_methods
# ? 1. list.clear() 
# numeric_value.clear() #it_returns None
# print(numeric_value)
# ? 2. list.copy()
# print(numeric_value.copy()) #Shallow_copy
# ? 3.count()
# print(numeric_value.count(12)) #int
# ? 4.append() - append at the end of the list
# numeric_value.append(2) #none
# print(numeric_value) 
# ? 5. extened() - used for adding multiple value at the end of a list
# numeric_value.extend([12,21,3,23,23,3]) #None
# print(numeric_value)


# ? 6.insert() - used for adding values with a specific poisition in a list and if the position is not exist it does not raise any error it upadtes the last index value
# numeric_value.insert(1233,12239892)
# print(len(numeric_value),numeric_value)
 
#? 7.pop() with index position it removes the last index value and if u specify the inedx position it remove that value ,if index not present it raises IndexError
# res = numeric_value.pop(333) #none
# print(res)

# ?8 .remove() value not present - value error,otherwise remove the value

# numeric_value.remove(32032)
# print(numeric_value)

# ? 9. reverse() - reverse the list ,not takes any parameters 

# numeric_value.reverse()
# print(numeric_value)

# ? 10.sort() -used for sorting asc or desc of the list
# TypeError: '<' not supported between instances of 'list' and 'int'    :   [12,21,[12,21]21]
# numeric_value.sort(reverse=False) #it prints same
# print(numeric_value)

# ? 11.index()

print(numeric_value.index(12)) #int index postiton