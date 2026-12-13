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

        if not seed:
            raise ValueError("Seed cannot be empty")
        if password_start < 1:
            raise ValueError("Password start must be >= 1")
        if password_length < 1:
            raise ValueError("Password length must be >= 1")

        current_string = seed
        n = 1
        required_length = password_start + password_length

        while len(current_string) < required_length:
            start_idx = n - 1

            if start_idx + n > len(current_string):
                break

            substring = current_string[start_idx:start_idx + n]

            reversed_substring = substring[::-1]

            current_string += reversed_substring

            n += 1

        start_idx = password_start - 1
        password = current_string[start_idx:start_idx + password_length]

        return password

    except FileNotFoundError:
        raise FileNotFoundError("input.txt not found in current directory")
    except ValueError as e:
        raise ValueError(f"Invalid input format: {e}")
    except Exception as e:
        raise RuntimeError(f"Error processing input: {e}")

if __name__ == '__main__':
    print(solve())
