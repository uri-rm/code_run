import ast
import re

_IDENT = r"[A-Za-z_]\w*"
_SIGNATURE_RE = re.compile(rf"^\s*({_IDENT})\s*\(\s*((?:{_IDENT}(?:\s*,\s*{_IDENT})*)?)\s*\)\s*$")


def parse_test_cases(test_str: str) -> dict:
    """Parsea un texto 'Input:... Output:...' (formato de los ejemplos)."""
    input_match = re.search(r"Input:(.*?)\s+Output:", test_str)
    output_match = re.search(r"Output:(.*)", test_str)

    input_val = ast.literal_eval(input_match.group(1).strip()) if input_match else None
    output_val = ast.literal_eval(output_match.group(1).strip()) if output_match else None

    return {"input": input_val, "output": output_val}


def parse_signature(signature: str) -> tuple[str, int]:
    """'sumNums(a, b)' -> ('sumNums', 2).  Lanza ValueError si no es una firma válida."""
    match = _SIGNATURE_RE.match(signature or "")
    if not match:
        raise ValueError(f"Invalid function signature: {signature!r}")
    name, params = match.groups()
    count = len([p for p in params.split(",") if p.strip()])
    return name, count


def build_args(num_params: int, test_input) -> list:
    """Convierte el `input` de un test case en la lista de argumentos de la función.

    * 0 parámetros  -> []
    * 1 parámetro   -> el input completo es el argumento (aunque sea una lista)
    * 2+ parámetros -> el input es la lista de argumentos
    """
    if num_params == 0:
        return []
    if num_params == 1:
        return [test_input]
    if not isinstance(test_input, list) or len(test_input) != num_params:
        raise ValueError(f"Test input must be a list of {num_params} arguments")
    return list(test_input)
