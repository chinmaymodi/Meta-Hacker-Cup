import time
start = time.time()

file = "homework_input.txt"
outputfile = "homework_output.txt"

INC = bytes(min(i + 1, 255) for i in range(256))


def main():
    with open(file, 'r') as f:
        t = int(f.readline())
        queries = [tuple(map(int, f.readline().split())) for _ in range(t)]

    max_b = max(b for _, b, _ in queries)

    omega = bytearray(max_b + 1)
    omega[2::2] = b"\x01" * (max_b // 2)
    for p in range(3, max_b + 1, 2):
        if omega[p] == 0:
            omega[p::p] = omega[p::p].translate(INC)

    events = []
    for qi, (a, b, k) in enumerate(queries):
        if k <= 8:
            events.append((a - 1, qi, -1, k))
            events.append((b, qi, 1, k))
    events.sort()

    used = sorted({k for _, _, k in queries if k <= 8})
    counts = dict.fromkeys(used, 0)
    answers = [0] * t
    prev = -1
    for coord, qi, sign, k in events:
        if coord > prev:
            segment = omega[prev + 1:coord + 1]
            for value in used:
                counts[value] += segment.count(value)
            prev = coord
        answers[qi] += sign * counts[k]

    with open(outputfile, 'w') as f:
        for ctr, val in enumerate(answers, start=1):
            f.write("Case #" + str(ctr) + ": " + str(val) + "\n")

    print(f'Total Time: {time.time() - start:.3f} seconds')


if __name__ == '__main__':
    main()
