"""Testkit reutilizavel para testes automatizados."""

from dataclasses import dataclass
from typing import Any, Callable


@dataclass
class TestCase:
    name: str
    func: Callable[[], Any]
    tags: list[str] | None = None


def run_suite(cases: list[TestCase]) -> dict:
    results = {"passed": 0, "failed": 0, "errors": []}
    for case in cases:
        try:
            case.func()
            results["passed"] += 1
        except AssertionError as e:
            results["failed"] += 1
            results["errors"].append({"name": case.name, "error": str(e)})
        except Exception as e:
            results["failed"] += 1
            results["errors"].append({"name": case.name, "error": f"{type(e).__name__}: {e}"})
    return results
