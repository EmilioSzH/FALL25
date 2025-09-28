
def binary_search(arr, low, high, x): 
    if high >= low:

        mid = (high + low) // 2
        if arr[mid] == x:
            return mid
        elif arr[mid] > x:
            return binary_search(arr, low, mid - 1, x)

        else:
            return binary_search(arr, mid + 1, high, x)

    else:
        return None


def checksum(array, target):
    array.sort()
    for i in range(len(array)):
        compliment = target - array[i]
        index = binary_search(array, 0, len(array)-1, compliment)
        if index is not None and index!=i: # don't add a number to itself
            print("yes")
            return
        else:
            continue

    print("no")
        
        
testarr = [10, 7, -2, 4, 2]
testtarget = 5

checksum(testarr, testtarget)
