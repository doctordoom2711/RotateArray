n = int(input("Enter array size: "))
arr = list(map(int, input("Enter elements: ").split()))

def rotate_left(arr, places):
    n = len(arr)
    places = places % n
    return arr[places:] + arr[:places]

print("Original:      ", arr)
print("Rotated 1 left:", rotate_left(arr, 1))
print("Rotated 2 left:", rotate_left(arr, 2))