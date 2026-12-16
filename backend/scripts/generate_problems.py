"""Genera db/problems.json y db/inserts.sql.

Cada reto nuevo se define con una solución de referencia en Python; los
`output` de los test cases se calculan ejecutándola, así nunca quedan mal.

Convención de `input` en los test cases:
  * función con 1 parámetro  -> `input` es el argumento tal cual (aunque sea una lista)
  * función con 2+ parámetros -> `input` es la lista de argumentos

Uso:  python scripts/generate_problems.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

NEW = []


def fmt(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    return json.dumps(v, ensure_ascii=False, separators=(",", ":"))


def P(title, description, signature, ref, cases):
    """cases: lista de tuplas con los argumentos de cada test."""
    nparams = len([p for p in signature[signature.index("(") + 1:-1].split(",") if p.strip()])
    tests = []
    for args in cases:
        out = ref(*args)
        out = json.loads(json.dumps(out))  # debe ser serializable a JSON
        inp = args[0] if nparams == 1 else list(args)
        tests.append({"input": inp, "output": out})
    first = cases[0]
    example = "Input: " + ", ".join(fmt(a) for a in first) + " Output: " + fmt(tests[0]["output"])
    NEW.append({"title": title, "description": description, "examples": example,
                "test_cases": tests, "function": signature})


def sql_str(s):
    return "'" + s.replace("\\", "\\\\").replace("'", "''") + "'"


def main():
    import spec_math_strings, spec_lists_logic
    spec_math_strings.register(P)
    spec_lists_logic.register(P)

    core = json.loads((ROOT / "db" / "problems_core.json").read_text(encoding="utf-8"))
    allp = core + NEW
    titles = [p["title"] for p in allp]
    assert len(titles) == len(set(titles)), "títulos duplicados"
    funcs = [re.match(r"\w+", p["function"]).group(0) for p in allp]
    assert len(funcs) == len(set(funcs)), "nombres de función duplicados"

    (ROOT / "db" / "problems.json").write_text(
        json.dumps(allp, indent=1, ensure_ascii=False), encoding="utf-8")

    lines = ["-- GENERADO por scripts/generate_problems.py. No editar a mano.",
             "-- Idempotente: solo inserta los retos cuyo título aún no existe.", ""]
    for p in allp:
        vals = ",".join(sql_str(x) for x in (
            p["title"], p["description"], p["examples"],
            json.dumps(p["test_cases"], ensure_ascii=False, separators=(",", ":")), p["function"]))
        lines.append(
            "INSERT INTO problem (title, description, examples, test_cases, `function`)\n"
            f"SELECT {vals} FROM DUAL\n"
            f"WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = {sql_str(p['title'])});")
    (ROOT / "db" / "inserts.sql").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(core)} originales + {len(NEW)} nuevos = {len(allp)} retos")


if __name__ == "__main__":
    main()
