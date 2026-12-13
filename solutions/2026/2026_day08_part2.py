import math

def get_char_at_position(seed, pos):
    seed_len = len(seed)

    if pos <= seed_len:
        return seed[pos - 1]

    current_pos = pos


    while current_pos > seed_len:

        n_est = int(math.sqrt(2 * current_pos))

        n = n_est

        while True:
            l_n = seed_len + n * (n + 1) // 2
            if l_n >= current_pos:
                break
            n += 1

        while n > 1:
            l_nm1 = seed_len + (n - 1) * n // 2
            if l_nm1 < current_pos:
                break
            n -= 1

        l_nm1 = seed_len + (n - 1) * n // 2
        k = current_pos - l_nm1


        current_pos = 2 * n - k

    return seed[current_pos - 1]

def solve():
    try:
        with open('input.txt', 'r') as f:
            lines = [line.strip() for line in f if line.strip()]

        if len(lines) < 3:
            raise ValueError("Input file must contain at least 3 non-empty lines")

        seed_line = lines[0]
        start_line = lines[1]
        length_line = lines[2]

        if "Seed:" not in seed_line:
            raise ValueError("First line must contain 'Seed:'")
        seed = seed_line.split("Seed:", 1)[1].strip()

        if "Password start:" not in start_line:
            raise ValueError("Second line must contain 'Password start:'")
        password_start_str = start_line.split("Password start:", 1)[1].strip()
        password_start = int(password_start_str)

        if "Password length:" not in length_line:
            raise ValueError("Third line must contain 'Password length:'")
        password_length_str = length_line.split("Password length:", 1)[1].strip()
        password_length = int(password_length_str)

        target_start = password_start + 100000000000000

        password_chars = []
        for i in range(password_length):
            pos = target_start + i
            char = get_char_at_position(seed, pos)
            password_chars.append(char)

        return "".join(password_chars)

    except FileNotFoundError:
        raise FileNotFoundError("input.txt not found in current directory")
    except ValueError as e:
        raise ValueError(f"Invalid input format: {e}")
    except Exception as e:
        raise RuntimeError(f"Error processing input: {e}")

if __name__ == '__main__':
    print(solve())
