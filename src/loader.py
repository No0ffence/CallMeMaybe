from pathlib import Path
import json
from pydantic import TypeAdapter, ValidationError
from .models import Func, Prompt, Output


class DataLoadError(Exception):
    pass


def read_data(functions_path: Path, tests_path: Path):
    validated_funcs = validate(functions_path, TypeAdapter(list[Func]))
    if not validated_funcs:
        raise DataLoadError("The functions list is empty")
    if len(validated_funcs) != len({x.name for x in validated_funcs}):
        raise DataLoadError("There are duplicates in the functions")
    validated_prompts = validate(tests_path, TypeAdapter(list[Prompt]))
    return validated_funcs, validated_prompts


def validate(path, ta: TypeAdapter[list]):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        validated_data = ta.validate_python(data)
    except FileNotFoundError as e:
        raise DataLoadError(f"Input file not found: {path}") from e
    except json.JSONDecodeError as e:
        raise DataLoadError(
            f"Invalid JSON in {path} (line {e.lineno}, column {e.colno}): {e.msg}") from e
    except OSError as e:
        raise DataLoadError(f"Failed to read file {path}: {e}") from e
    except ValidationError as e:
        raise DataLoadError(f"Invalid data schema in {path}: {e}") from e
    return validated_data


def write_output(outputs: list[Output],
                 path: Path = Path("data/output/function_calls.json")):
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump([obj.model_dump() for obj in outputs], f, indent=2)
    except OSError as e:
        raise DataLoadError(f"Failed to write output file {path}: {e}") from e
