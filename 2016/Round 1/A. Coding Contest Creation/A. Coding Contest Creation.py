import time
start = time.time()

file = "coding_contest_creation_input.txt"
outputfile = "coding_contest_creation_output.txt"

STEP = [0] * 100
for g in range(1, 100):
    STEP[g] = (g + 9) // 10

CEIL = [0] * 101
for v in range(1, 101):
    CEIL[v] = v - 97 if v > 97 else 0


def solve(input_array):
    ans = 0
    used = 0
    last = 0
    step = STEP
    ceil = CEIL
    for i in input_array:
        if used == 0 or used == 4:
            slot = ceil[i]
            ans += slot
            used = slot + 1
            last = i
        else:
            gap = i - last
            if gap > 0:
                slot = used - 1 + step[gap]
                c = ceil[i]
                if c > slot:
                    slot = c
                if slot < 4:
                    ans += slot - used
                    used = slot + 1
                    last = i
                    continue
            ans += 4 - used
            slot = ceil[i]
            ans += slot
            used = slot + 1
            last = i
    if used != 4:
        ans += 4 - used
    return str(ans)

def main():
    output = []
    with open(file, 'r') as f:
        for _ in range(int(f.readline())):
            f.readline()
            arr = list(map(int, f.readline().split()))
            output.append(solve(arr))

    with open(outputfile, 'w') as f:
        for ctr, val in enumerate(output, start=1):
            f.write("Case #" + str(ctr) + ": " + str(val) + "\n")

    print(f'Total Time: {time.time() - start:.3f} seconds')


if __name__ == '__main__':
    main()
