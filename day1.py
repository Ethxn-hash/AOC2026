x = list()
while True:
  line = input().strip()
  if line == "":
    break
  x.append(line)
  
y = set(x)
dict1 = dict.fromkeys(y, 0)
print(x)
print(y)
for a in x:
  dict1[a] += 1

sort = sorted(dict1.items(), key=lambda x: x[1])
reverse_sort = sort[::-1]
print(reverse_sort)
