# 5 - Testes Automatizados

Plataforma de testes automatizados (unitarios, integracao, E2E, API, performance) com skills de QA para agentes de IA, harness de avaliacao e CI.

## Objetivo de aprendizagem
Construir uma plataforma profissional de testes automatizados em Python, integrando pytest, Playwright, API testing, harness de avaliacao de skills e pipelines de CI.

## Stack principal
- Python 3.12+
- Pytest + pytest-asyncio + pytest-cov
- Playwright (E2E web)
- httpx (testes de API)
- Selenium (alternativa E2E)
- Allure / pytest-html (relatorios)
- Locust / k6 (performance)
- Hypothesis (property-based)
- Ruff / Black / Mypy (qualidade)
- GitHub Actions (CI)

## Agentes e MCPs recomendados (open source)
- agentmantis/test-skills (skills Playwright E2E para agentes)
- fishzjp/qa-skills (pipeline QA: requisitos -> estrategia -> casos -> execucao -> regressao)
- mejbaurbahar/software-tester-skills (97 skills + 21 slash commands)
- LambdaTest/agent-skills (skills por framework: Playwright, Selenium, Cypress, Appium, JUnit, Jest, etc.)
- automata-network/agent-skills (web testing skills)
- Anyesh/skillprobe (testes E2E de skills)
- amd/skillscope (harness de testes de skills)
- darkrishabh/agent-skills-eval (runner de avaliacao de skills)
- nickderobertis/skilltest (framework de teste de skills)
- skills: python-testing-patterns, test-automation, flaky-test-management, cicd-testing

## APIs e funcoes principais
### Harness de testes (CLI)
- test run unit - executar testes unitarios
- test run integration - testes de integracao
- test run e2e - testes end-to-end (Playwright)
- test run api - testes de API (httpx)
- test run perf - testes de performance (Locust)
- test run all - suite completa
- test report - gerar relatorio (Allure/HTML)
- test coverage - cobertura de codigo
- test skill eval - avaliar skill (with/without skill)
- test skill probe - provar skill em ambiente real

### Funcoes de teste
- Fixtures: setup/teardown, factories, mocks
- Parametrizacao: @pytest.mark.parametrize
- Marcadores: smoke, regression, slow, integration
- Page Object Model (POM) para E2E
- API client com autenticacao
- Assertions: web-first (Playwright), schema (pydantic)
- Relatorios: JUnit XML, Allure, HTML

### CI/CD
- GitHub Actions: lint, test, coverage, deploy
- Quality gates: cobertura minima, zero flaky
- Sharding/parallelizacao

## Estrutura de pastas
src/
  testkit/    # framework de testes reutilizavel
  fixtures/   # fixtures compartilhadas
  clients/    # clientes de API
  pages/      # Page Object Models
tests/
  unit/
  integration/
  e2e/
  api/
  performance/
docs/
config/
scripts/

## Como iniciar
1. Criar venv: python -m venv .venv
2. Ativar: .venv\Scripts\activate
3. Instalar: pip install -r requirements.txt
4. Instalar browsers: playwright install
5. Rodar testes: pytest
6. Rodar E2E: pytest tests/e2e
7. Rodar cobertura: pytest --cov=src --cov-report=html
path: E:\Projetos\5 - Testes Automatizados\README.md
## Seguranca
- Segredos via variaveis de ambiente (.env, nunca commitado).
- CORS configuravel via CORS_ORIGINS.
- API key opcional via header X-API-Key (API_KEY).
- Validacao de entrada com Pydantic.
- .gitignore exclui .env, venv, referencias e bancos locais.

## Links
- Repositorio: https://github.com/MillerRN01/testes-automatizados
- GitHub Pages: https://millerrn01.github.io/testes-automatizados/
