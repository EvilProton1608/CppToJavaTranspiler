def preprocess(code):
    lines = code.split("\n")
    cleaned = []

    for line in lines:
        line = line.strip()

        if "#include" in line:
            continue
        if "using namespace std" in line:
            continue

        cleaned.append(line)

    return cleaned