billete = [100, 50, 20, 10]
cant = [1, 2, 3, 5]
usar = [0, 0, 0, 0]
mont = 180
n = 4
for i in range(n):
    while mont >= billete[i] and cant[i] > 0:
        mont = mont - billete[i]
        cant[i] = cant[i] - 1
        usar[i] = usar[i] + 1
for i in range(n):
    if usar[i] > 0:
        print(billete[i], usar[i])