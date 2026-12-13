def solve() -> int:
    try:
        with open('input.txt', 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        return 0

    total_instructions = 0

    for line in lines:
        barcode = line.strip()
        if not barcode:
            continue

        L = len(barcode)
        min_k = L

        for k in range(1, L + 1):
            required = [None] * k
            valid = True

            for i in range(L):
                char = barcode[i]
                if char == '?':
                    continue

                idx = i % k

                if required[idx] is None:
                    required[idx] = char
                else:
                    if required[idx] != char:
                        valid = False
                        break

            if valid:
                min_k = k
                break

        total_instructions += min_k

    return total_instructions


if __name__ == '__main__':
    print(solve())
