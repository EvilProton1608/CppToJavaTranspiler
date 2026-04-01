try:
    from .parser import preprocess
    from .rules import apply_rules
    from .generator import generate_java
except ImportError:  # Allows running as a script: python backend/main.py
    from parser import preprocess
    from rules import apply_rules
    from generator import generate_java

def transpile(code, use_ai=False):

    if use_ai:
        try:
            from .ai_engine import ai_convert
        except ImportError:
            from ai_engine import ai_convert

        return ai_convert(code)

    # Rule-based pipeline
    cleaned = preprocess(code)
    converted = apply_rules(cleaned)
    java_code = generate_java(converted)

    return java_code


if __name__ == "__main__":
    with open("../input/input.cpp", "r") as f:
        cpp_code = f.read()

    java_code = transpile(cpp_code, use_ai=False)

    with open("../output/Output.java", "w") as f:
        f.write(java_code)

    print("✅ Transpilation Complete!")