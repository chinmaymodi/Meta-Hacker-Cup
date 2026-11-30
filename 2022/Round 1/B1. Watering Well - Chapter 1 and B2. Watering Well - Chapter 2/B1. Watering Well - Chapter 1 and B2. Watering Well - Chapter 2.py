import time

start = time.time()

from operator import mul

MOD = 1000000007

file1 = "watering_well_chapter_1_input.txt"
file2 = "watering_well_chapter_2_input.txt"
files = [file1, file2]
outputfile1 = "watering_well_chapter_1_output.txt"
outputfile2 = "watering_well_chapter_2_output.txt"
output_files = [outputfile1, outputfile2]

def run_file(in_path, out_path):

    with open(in_path, "rb") as f:
        data = f.read().split()
    idx = 0
    int_ = int
    t = int_(data[idx]); idx += 1

    out_lines = []
    append = out_lines.append
    mi = MOD

    for case in range(1, t + 1):
        m = int_(data[idx]); idx += 1
        trees = list(map(int_, data[idx:idx + 2 * m])); idx += 2 * m

        n = int_(data[idx]); idx += 1
        w = list(map(int_, data[idx:idx + 2 * n])); idx += 2 * n
        wx = w[0::2]
        wy = w[1::2]

        sx = sum(wx) % mi
        sy = sum(wy) % mi
        ss = (
            sum(map(mul, wx, wx)) + sum(map(mul, wy, wy))
        ) % mi

        tx = trees[0::2]
        ty = trees[1::2]
        s1 = sum(map(mul, tx, tx)) + sum(map(mul, ty, ty))
        ans = (
            n * s1
            - 2 * sx * sum(tx)
            - 2 * sy * sum(ty)
            + len(tx) * ss
        ) % mi

        append("Case #" + str(case) + ": " + str(ans) + "\n")

    with open(out_path, "w") as f:
        f.writelines(out_lines)
    print(f"Total Time: {time.time() - start:.3f} seconds")


def main():
    for in_path, out_path in zip(files, output_files):
        run_file(in_path, out_path)


if __name__ == "__main__":
    main()
