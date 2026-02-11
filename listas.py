def double(arr):
    for i in range(len(arr)):
        arr[i] = arr[i] * 2
    return arr


def maximum(arr):
    maximo = arr[0]
    for i in range(1, len(arr)):
        if maximo < arr[i]:
            maximo = arr[i]
    return maximo


def average(arr):
    return sum(arr) / len(arr)


def main():
    arr = [22, 4, 15, 53, 20, 31, 1]

    print("Arreglo original:", arr)
    print("Multiplicado por 2:", double(arr.copy()))
    print("Elemento mayor:", maximum(arr))
    print("Promedio:", average(arr))


main()