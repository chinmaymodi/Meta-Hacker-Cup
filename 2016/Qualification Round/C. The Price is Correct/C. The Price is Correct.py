import time
start = time.time()

file = "the_price_is_correct_input.txt"
outputfile = "the_price_is_correct_output.txt"

def solve(input_array, max_cost):
    n = len(input_array)
    if sum(input_array) <= max_cost:
        return n * (n + 1) // 2

    ans = 0
    left = 0
    total = 0
    for right in range(n):
        total += input_array[right]
        while total > max_cost:
            total -= input_array[left]
            left += 1
        ans += right - left + 1
    return ans

def main():
    output = []
    with open(file, 'rb') as f:
        for _ in range(int(f.readline())):
            _, p = map(int, f.readline().split())
            prices = list(map(int, f.readline().split()))
            output.append(solve(prices, p))

    with open(outputfile, 'w') as f:
        f.write("\n".join(f"Case #{ctr}: {val}" for ctr, val in enumerate(output, start=1)))

    print(f'Total Time: {time.time() - start:.3f} seconds')


if __name__ == '__main__':
    main()
