import time
start = time.time()

file = "dim_sum_delivery_input.txt"
outputfile = "dim_sum_delivery_output.txt"

def solve(rows, columns):
    # since we need to reach R slower for Alice, or C slower for Bob
    # this is just a stupid problem of moving as little as possible
    # i.e., both move 1 cell at a time
    # so the winner is, whoever's R/C value is greater
    return 'YES' if rows > columns else 'NO'

def main():
    output = []
    with open(file, 'rb') as f:
        for _ in range(int(f.readline())):
            r, c, _, _ = map(int, f.readline().split())
            output.append(solve(r, c))

    with open(outputfile, 'w') as f:
        f.write("\n".join(f"Case #{ctr}: {val}" for ctr, val in enumerate(output, start=1)))

    print(f'Total Time: {time.time() - start:.3f} seconds')


if __name__ == '__main__':
    main()
