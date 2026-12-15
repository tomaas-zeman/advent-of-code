def run(data: list[str], is_test: bool):
    acc = 2026

    for line in data:
        line = line.replace("+ -", "-").replace("- -", "+").replace("acc = ", "")

        if "if" in line:
            acc = eval(line + " else acc")
        else:
            acc = eval(line)

    return acc


test_result = 3545
