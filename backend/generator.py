def generate_java(lines):
    output = []

    output.append("import java.util.*;")
    output.append("public class Main {")

    # Add scanner if needed
    output.append("    static Scanner scanner = new Scanner(System.in);")

    for line in lines:
        output.append("    " + line)

    output.append("}")

    return "\n".join(output)