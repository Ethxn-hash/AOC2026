x = list(input())
x.insert(0, 'r')
order = ["r", "o", "y", "g", "b", "v"]
distance = 0
for a in range(0, len(x)-1):
    if order.index(x[a]) > order.index(x[a+1]):
        distance += 6 - (order.index(x[a]) - order.index(x[a+1]))
    if order.index(x[a]) < order.index(x[a+1]):
        distance += order.index(x[a+1]) - order.index(x[a])
   # print(distance)
    if order.index(x[a]) == order.index(x[a+1]):
        distance += 6

print(distance)

