def run(data: list[str], is_test: bool):
    seed = data[0].split(": ")[1]
    start = int(data[1].split(": ")[1])
    length = int(data[2].split(": ")[1])

    text = seed
    i = 0

    while len(text) < 1000 * start + length:
        text += text[i : 2 * i + 1][::-1]
        i += 1

    return text[start - 1 : start + length - 1]


test_result = "dceacbed"
