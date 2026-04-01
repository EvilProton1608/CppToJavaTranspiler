def apply_rules(lines):
    converted = []

    for line in lines:

        # cout → System.out
        if "cout <<" in line:
            content = line.replace("cout <<", "").replace(";", "")
            converted.append(f"System.out.println({content});")
            continue

        # cin → Scanner
        if "cin >>" in line:
            var = line.replace("cin >>", "").replace(";", "").strip()
            converted.append(f"{var} = scanner.nextInt();")
            continue

        # main function
        if "int main()" in line:
            converted.append("public static void main(String[] args) {")
            continue

        converted.append(line)

    return converted