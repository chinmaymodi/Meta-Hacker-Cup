import time
start = time.time()

file = "traffic_control_input.txt"

output = []

def solve(r, c, top_left, top_right):
    minsum = r + c - 1
    if top_left < minsum or top_right < minsum:
        return "Impossible"
    ans = "Possible\n"
    grid = [[1 for _ in range(c)] for _ in range(r)]
    grid[0][0] = top_left - (r + c - 2)
    grid[0][-1] = top_right - (r + c - 2)
    ans += '\n'.join([' '.join(map(str, row)) for row in grid])
    return ans

def main():
    with (open(file, 'r') as f):
        t = int(f.readline())
        for _ in range(t):
            n, m, a, b = list(map(int, f.readline().strip().split()))
            output.append(solve(n, m, a, b))

    outputfile = "traffic_control_output.txt"
    with open(outputfile, 'w') as f:
        for ctr, val in enumerate(output, start=1):
            f.write("Case #" + str(ctr) + ": " + val + "\n")
    print(f'Total Time: {time.time() - start:.3f} seconds')

if __name__ == '__main__':
    main()