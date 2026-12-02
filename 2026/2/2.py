distance = 0

with open("input.txt", "r", encoding="utf-8") as f:
    line = f.readline().strip()
    f.close()

#replace letters with numbers
line = line.replace("r", "6")
line = line.replace("o", "1")
line = line.replace("y", "2")
line = line.replace("g", "3")
line = line.replace("b", "4")
line = line.replace("v", "5")

#convert to list
distlist = list(line)

#part 2: sort
distlist.sort(reverse=True)

# calculate distance
prev = 0
for i in distlist:
    #first number
    if (prev == 0):
        distance += int(i) 
    #full loop   
    elif (prev == int(i)):
        distance += 6
    #positive jump
    elif (int(i) > prev):
        print("positive jump")
        distance += (int(i) - prev)
    #back to 0 jump
    else:
        print("negative jump")
        distance += (6 + (int(i) - prev))
    print("i see" , i , ". distance is now " , distance)
    prev = int(i)

print(distlist)
print(distance)

# 3364 is too high