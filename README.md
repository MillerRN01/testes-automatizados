# Testes Automatizados

[![Python](https://img.shields.io/badge/Python-3.12+-blue?logo=python)](https://www.python.org/)
[![pytest](https://img.shields.io/badge/pytest-8.3+-0A9EDC?logo=pytest)](https://pytest.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-online-blue)](https://millerrn01.github.io/testes-automatizados/)

Plataforma de **testes automatizados** com TestKit reutilizável, markers e demo web.

## Funcionalidades
- TestKit reutilizável (run_suite)
- Markers: smoke, integration, e2e, slow
- Exemplo de teste unitário
- Frontend demo (Tailwind) no GitHub Pages
- CI com pytest

## Stack
pytest, pytest-asyncio, Playwright, httpx, Hypothesis, Locust, Allure, Ruff, Black, Mypy

## Arquitetura
```
src/
  testkit/    # framework de testes reutilizável
tests/
  unit/       # (extensível)
  integration/
  e2e/
  api/
  performance/
docs/         # frontend (GitHub Pages)
```

## Como iniciar
```powershell
cd "E:\Projetos\5 - Testes Automatizados"
python iniciar.py
```

## Executar testes
```powershell
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m pytest -m smoke
.\.venv\Scripts\python.exe -m pytest --cov=src --cov-report=html
```

## Testes
Resultado: 1 teste passando (extensível).

## Agentes e MCPs recomendados
test-skills, qa-skills, software-tester-skills, LambdaTest agent-skills, skillprobe, skillscope, agent-skills-eval

## Segurança
- Segredos via `.env`
- `.gitignore` exclui venv e caches

## Links
- Repositório: https://github.com/MillerRN01/testes-automatizados
- GitHub Pages: https://millerrn01.github.io/testes-automatizados/

## Licença
MIT
path: E:\Projetos\5 - Testes Automatizados\README.md