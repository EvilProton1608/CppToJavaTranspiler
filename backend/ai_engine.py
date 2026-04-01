from __future__ import annotations

from functools import lru_cache


DEFAULT_MODEL = "Salesforce/codegen-350M-mono"


class AiDependencyError(RuntimeError):
    pass


@lru_cache(maxsize=1)
def _get_generator(model: str = DEFAULT_MODEL):
    try:
        from transformers import pipeline  # type: ignore
    except ModuleNotFoundError as exc:
        raise AiDependencyError(
            "AI mode requires extra dependencies that are not installed. "
            "Install them with: python -m pip install -r requirements-ai.txt"
        ) from exc

    try:
        return pipeline("text-generation", model=model)
    except Exception as exc:
        raise AiDependencyError(
            "Failed to initialize the transformers text-generation pipeline. "
            "You may need an ML backend such as PyTorch. "
            "Try: pip install torch"
        ) from exc


def ai_convert(code: str, *, model: str = DEFAULT_MODEL, max_length: int = 300) -> str:
    prompt = f"// Convert C++ to Java\n{code}\n// Java code:\n"
    generator = _get_generator(model)
    result = generator(prompt, max_length=max_length, do_sample=False)
    return result[0]["generated_text"]