def solve() -> int:
    try:
        with open('input.txt', 'r') as f:
            content = f.read()
    except FileNotFoundError:
        return 0

    barcode = "".join(content.split())
    L = len(barcode)

    if L == 0:
        return 0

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
            return k

    return L

if __name__ == '__main__':
    print(solve())
