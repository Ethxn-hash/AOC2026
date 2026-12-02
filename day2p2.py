x = list(input())
order = ["r", "o", "y", "g", "b", "v"]
dict1 = {'r': 0, 
        'o': 0, 
        'y': 0, 
        'g': 0, 
        'b': 0, 
        'v': 0
    }

for i in x:
    dict1[i] += 1
#print(dict1)
final = ""
for b in range(0, dict1['r']):
    final += "r"
for c in range(0, dict1['v']):
    final += "v"
for d in range(0, dict1['b']):
    final += "b"
for e in range(0, dict1['g']):
    final += "g"
for f in range(0, dict1['y']):
    final += "y"
for g in range(0, dict1['o']):
    final += "o"
#print(final)
distance = 0

for a in range(0, len(final)-1):
    if order.index(final[a]) > order.index(final[a+1]):
        distance += 6 - (order.index(final[a]) - order.index(final[a+1]))
    if order.index(final[a]) < order.index(final[a+1]):
        distance += order.index(final[a+1]) - order.index(final[a])
   # print(distance)
    if order.index(final[a]) == order.index(final[a+1]):
        distance += 6





print(distance + 6)