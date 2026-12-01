from pathlib import Path

import pytest
from playwright.sync_api import Page, expect


PROJECT_PAGE = Path(__file__).resolve().parents[1] / "docs" / "index.html"


@pytest.mark.e2e
def test_project_page_has_clear_identity(page: Page) -> None:
    page.goto(PROJECT_PAGE.as_uri())

    expect(page.get_by_role("heading", name="Testes claros. Entregas mais confiáveis.")).to_be_visible()
    expect(page.get_by_text("o resultado no terminal é apenas ilustrativo", exact=False)).to_be_visible()


@pytest.mark.e2e
def test_project_page_documents_local_test_commands(page: Page) -> None:
    page.goto(PROJECT_PAGE.as_uri())

    expect(page.locator("code").filter(has_text="python -m pytest -q")).to_be_visible()
    expect(page.locator("code").filter(has_text="playwright install chromium")).to_be_visible()


@pytest.mark.e2e
def test_project_navigation_has_repository_link(page: Page) -> None:
    page.goto(PROJECT_PAGE.as_uri())

    link = page.get_by_role("link", name="Repositório")
    expect(link).to_have_attribute("href", "https://github.com/MillerRN01/testes-automatizados")
