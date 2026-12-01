import time
start = time.time()

file = "cooking_the_books_input.txt"
outputfile = "cooking_the_books_output.txt"

def solve(num):
    digits = [int(i) for i in num]
    largest_to_right = []
    smallest_to_right = []
    smallest_nonzero_to_right = []
    n = len(digits)
    for i in range(n-1, -1, -1):
        if not largest_to_right or digits[i] > largest_to_right[-1][0]:
            largest_to_right.append((digits[i], i))
        if not smallest_to_right or digits[i] < smallest_to_right[-1][0]:
            smallest_to_right.append((digits[i], i))
        if digits[i] != 0 and (not smallest_nonzero_to_right or digits[i] < smallest_nonzero_to_right[-1][0]):
            smallest_nonzero_to_right.append((digits[i], i))

    smallest = list(digits)
    largest = list(digits)
    for i in range(n-1):
        while largest_to_right and largest_to_right[-1][1] <= i:
            largest_to_right.pop()
        if largest_to_right and digits[i] < largest_to_right[-1][0]:
            temp = largest[i]
            largest[i] = largest_to_right[-1][0]
            largest[largest_to_right[-1][1]] = temp
            break
    for i in range(n-1):
        while smallest_to_right and smallest_to_right[-1][1] <= i:
            smallest_to_right.pop()
        while smallest_nonzero_to_right and smallest_nonzero_to_right[-1][1] <= i:
            smallest_nonzero_to_right.pop()
        candidates = smallest_nonzero_to_right if i == 0 else smallest_to_right
        if candidates and digits[i] > candidates[-1][0]:
            temp = smallest[i]
            smallest[i] = candidates[-1][0]
            smallest[candidates[-1][1]] = temp
            break
    return ''.join(str(i) for i in smallest) + ' ' + ''.join(str(i) for i in largest)


def main():
    output_array = []
    with (open(file, 'r') as f):
        t = int(f.readline())
        for _ in range(t):
            v = f.readline().strip()
            output_array.append(solve(v))


    with open(outputfile, 'w') as f:
        for ctr, val in enumerate(output_array, start=1):
            f.write("Case #" + str(ctr) + ": " + val + "\n")
            ctr += 1
    print(f'Total Time: {time.time() - start:.3f} seconds')
if __name__ == '__main__':
    main()