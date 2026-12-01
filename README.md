# Testes Automatizados

Base enxuta para testes automatizados em Python, com pytest, uma pequena utilidade reutilizável de execução de casos e uma apresentação web publicada pelo GitHub Pages.

[![CI](https://github.com/MillerRN01/testes-automatizados/actions/workflows/ci.yml/badge.svg)](https://github.com/MillerRN01/testes-automatizados/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)

## O que está incluído

- Testes pytest com fixtures e markers para organizar cenários.
- `src/testkit`, uma utilidade simples para executar casos e coletar falhas sem interromper o restante da suíte.
- Playwright e pytest-playwright para testes E2E no navegador.
- GitHub Actions para executar os testes em pushes e pull requests.
- Página estática responsiva em `docs/`, sem dependência de CDN ou execução de JavaScript para o conteúdo principal.

Esta é uma base de demonstração e expansão, não um framework de testes completo. As ferramentas de performance, property-based testing e relatórios avançados podem ser adicionadas quando um projeto precisar delas.

## Tecnologias

| Tecnologia | Uso |
|---|---|
| Python 3.12+ | Linguagem e ambiente da CI |
| pytest, pytest-asyncio | Execução e estrutura dos testes |
| pytest-cov, pytest-html, pytest-xdist | Cobertura, relatórios HTML e execução paralela |
| Playwright, pytest-playwright | Automação de navegador para cenários E2E |
| httpx, python-dotenv | Cliente HTTP e suporte a variáveis de ambiente |

## Estrutura

```text
.
├── .github/workflows/   # CI e publicação do GitHub Pages
├── docs/                # Página do projeto
├── src/testkit/         # Utilidade reutilizável
├── tests/               # Testes unitários e de interface
├── iniciar.py           # Inicializador opcional para Windows
├── pytest.ini           # Markers e configuração do pytest
└── requirements.txt     # Dependências do projeto
```

## Requisitos

- Python 3.12 ou superior.
- Para testes E2E locais: Chromium instalado pelo Playwright.

## Instalação e execução

### Windows (PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe -m pytest -q
```

### Outros sistemas

```bash
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest -q
```

Para selecionar um grupo de testes por marker:

```bash
python -m pytest -m smoke
python -m pytest -m e2e
```

Para gerar cobertura:

```bash
python -m pytest --cov=src --cov-report=html
```

Os markers `smoke`, `integration`, `e2e` e `slow` estão registrados em `pytest.ini`. Um marker só selecionará testes depois de ser aplicado a eles.

## Utilitário `testkit`

`TestCase` agrupa um nome, uma função e tags opcionais. `run_suite` executa os casos e devolve totais de sucesso e falha, incluindo as mensagens de erro:

```python
from src.testkit.core import TestCase, run_suite

def verifica_soma():
    assert 1 + 1 == 2

resultados = run_suite([TestCase("soma", verifica_soma, tags=["smoke"])])
```

Use pytest diretamente quando precisar de fixtures e relatórios detalhados de falhas. O utilitário é independente e não substitui o runner pytest.

## Integração contínua e página

- **CI:** `.github/workflows/ci.yml` instala as dependências, Chromium e executa `pytest`.
- **GitHub Pages:** `.github/workflows/pages.yml` publica o conteúdo de `docs/` quando há push para `main`.
- **Página do projeto:** <https://millerrn01.github.io/testes-automatizados/>

O exemplo de saída exibido na página é estático e ilustrativo; ele não representa uma execução iniciada pelo navegador.

## Segurança e configuração

Não armazene credenciais, tokens ou dados sensíveis no repositório. Use variáveis de ambiente ou um arquivo `.env` local, fora do controle de versão. Os testes e a página de demonstração não exigem credenciais.

## Licença

Ainda não há um arquivo de licença no repositório. Os termos de uso e redistribuição precisam ser definidos pelos mantenedores antes de apresentar o projeto como licenciado sob MIT ou outra licença.
