print ("advent of code day 1")

d = []

#read the numbers into a list
with open("input.txt", "r", encoding="utf-8") as f:
    line = f.readline()
    while line:
        d.append(line.strip())
        line = f.readline()
    f.close()

#print(d)

#get the counts of each
c = {}

for i in range(999):
    c[i] = d.count(str(i))

#print(c)

#filter out low-frequency
b = c.copy()

for i in c:
    if c.get(i) <= 5:
        b.pop(i)

print("part 1")
print(b)
print(189 * 218 * 487)

#filter out high-frequency (part 2)
a = c.copy()

for i in c:
    val = c.get(i)
    if val > 2 or val <= 0:
        a.pop(i)

print('part 2')
print(a)
print(478 * 612 * 773)