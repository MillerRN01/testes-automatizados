import socket
import subprocess
import time
import pytest
from playwright.sync_api import Page, expect


def _free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


@pytest.mark.e2e
def test_modal_produto_estoque(page: Page):
    port = _free_port()
    proc = subprocess.Popen(["python", "-m", "http.server", str(port)], cwd="E:/Projetos/2 - Estoque e Vendas/docs", stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    msgs = []
    page.on("console", lambda m: msgs.append(m.text))
    try:
        page.goto(f"http://127.0.0.1:{port}/index.html")
        page.wait_for_timeout(3000)
        print("PROD DATA.JSON:", page.evaluate("fetch('data.json').then(r=>r.status)"))
        print("EMBEDDED:", page.evaluate("typeof embeddedData !== 'undefined' ? (embeddedData ? embeddedData.length : 'null') : 'undefined'"))
        print("CONSOLE:", msgs)
        print("PROD BUTTONS:", page.locator("#prodBody button").count())
        first = page.locator("#prodBody button").first
        if first.count() == 0:
            pytest.skip("Sem produtos carregados")
        first.click()
        modal = page.locator("#modal")
        expect(modal).to_be_visible()
        expect(modal.locator("#modalTitle")).not_to_be_empty()
    finally:
        proc.terminate()


@pytest.mark.e2e
def test_modal_imagem_produto(page: Page):
    port = _free_port()
    proc = subprocess.Popen(["python", "-m", "http.server", str(port)], cwd="E:/Projetos/2 - Estoque e Vendas/docs", stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    try:
        page.goto(f"http://127.0.0.1:{port}/index.html")
        page.wait_for_timeout(3000)
        first = page.locator("#prodBody button").first
        if first.count() == 0:
            pytest.skip("Sem produtos carregados")
        first.click()
        modal = page.locator("#modal")
        expect(modal).to_be_visible()
        expect(modal.locator("#modalImg")).to_be_visible()
    finally:
        proc.terminate()


@pytest.mark.e2e
def test_modal_ticket_atendimento(page: Page):
    port = _free_port()
    proc = subprocess.Popen(["python", "-m", "http.server", str(port)], cwd="E:/Projetos/4 - Atendimento e Chamados/docs", stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    try:
        page.goto(f"http://127.0.0.1:{port}/index.html")
        page.wait_for_timeout(3000)
        first = page.locator("#tbody button").first
        if first.count() == 0:
            pytest.skip("Sem tickets carregados")
        first.click()
        modal = page.locator("#modal")
        expect(modal).to_be_visible()
        expect(modal.locator("#modalTitle")).not_to_be_empty()
    finally:
        proc.terminate()
    port = _free_port()
    proc = subprocess.Popen(["python", "-m", "http.server", str(port)], cwd="E:/Projetos/4 - Atendimento e Chamados/docs", stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    msgs = []
    page.on("console", lambda m: msgs.append(m.text))
    try:
        page.goto(f"http://127.0.0.1:{port}/index.html")
        page.wait_for_timeout(3000)
        print("TICKET DATA.JSON:", page.evaluate("fetch('data.json').then(r=>r.status)"))
        print("CONSOLE:", msgs)
        print("TICKET BUTTONS:", page.locator("#tbody button").count())
        first = page.locator("#tbody button").first
        if first.count() == 0:
            pytest.skip("Sem tickets carregados")
        first.click()
        modal = page.locator("#modal")
        expect(modal).to_be_visible()
        expect(modal.locator("#modalTitle")).not_to_be_empty()
    finally:
        proc.terminate()
