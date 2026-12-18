data = input("Enter your input:")
max = 1
count = 1
startPos = 0
max_value = data[0]
for i in range (0 , len(data)):
    if data[i] == data[i-1]:
        count= count + 1
        startPos = i
        print(startPos)
        if count > max:
            max = count
            max_value = data[i]
    else:
        count = 1
        
print(max_value,max)
print(startPos - max +1)