numbers = {10,20,30,40, 20}
print(numbers)
numbers.add(50)
print(numbers)
numbers.remove(30)
print(numbers)
new_numbers = {40,50,60,70}
print(numbers.union(new_numbers))
print(numbers.intersection(new_numbers))
print(numbers.difference(new_numbers))
