from src.testkit.core import TestCase as SuiteCase, run_suite


def test_run_suite_collects_success_and_failures() -> None:
    def fail() -> None:
        raise AssertionError("valor inesperado")

    result = run_suite([
        SuiteCase("pass", lambda: None),
        SuiteCase("fail", fail),
    ])

    assert result == {
        "passed": 1,
        "failed": 1,
        "errors": [{"name": "fail", "error": "valor inesperado"}],
    }
