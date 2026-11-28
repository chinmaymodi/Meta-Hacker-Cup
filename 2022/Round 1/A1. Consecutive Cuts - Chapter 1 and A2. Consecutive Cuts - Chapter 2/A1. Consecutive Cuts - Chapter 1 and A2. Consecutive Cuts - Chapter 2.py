import time

file1 = "consecutive_cuts_chapter_1_input.txt"
file2 = "consecutive_cuts_chapter_2_input.txt"
files = [file1, file2]
outputfile1 = "consecutive_cuts_chapter_1_output.txt"
outputfile2 = "consecutive_cuts_chapter_2_output.txt"
output_files = [outputfile1, outputfile2]


def is_nonzero_rotation(a, b):
    parts = a.split(b',')
    rotated = b','.join(parts[1:] + parts[:-1])
    return b in rotated


def solve(n, k, a, b):
    if k == 0:
        return a == b

    if n == 2:
        if k % 2 == 0:
            return a == b
        return is_nonzero_rotation(a, b)

    if k == 1:
        return is_nonzero_rotation(a, b)

    return b in a + b',' + a


def main():
    for file, outputfile in zip(files, output_files):
        start = time.time()

        with open(file, 'rb') as f:
            t = int(f.readline())
            out = []

            for tc in range(1, t + 1):
                n, k = map(int, f.readline().split())
                a = f.readline().rstrip().replace(b' ', b',')
                b = f.readline().rstrip().replace(b' ', b',')

                verdict = 'YES' if solve(n, k, a, b) else 'NO'
                out.append(f"Case #{tc}: {verdict}")

        with open(outputfile, 'w') as f:
            f.write('\n'.join(out) + '\n')

        print(f'Total Time: {time.time() - start:.3f} seconds')


if __name__ == '__main__':
    main()
