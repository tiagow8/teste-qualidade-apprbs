import pytest
import time
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from datetime import datetime
import os
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def wait_page_loaded(driver):
    WebDriverWait(driver, 20).until(
        lambda d: d.execute_script("return document.readyState") == "complete"
    )


BASE_URL = "https://qualidade.apprbs.com.br/site"


# ===============================
# CONFIGURAÇÃO DRIVER
# ===============================
@pytest.fixture(scope="function")
def driver(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    yield driver

    driver.quit()


# ===============================
# HOOK PARA SCREENSHOT AUTOMÁTICO
# ===============================
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        if driver:
            os.makedirs("screenshots", exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_name = f"screenshots/FAIL_{item.name}_{timestamp}.png"
            driver.save_screenshot(file_name)
            print(f"\n📸 Screenshot salvo em: {file_name}")


# ===============================
# 1️⃣ TESTE DE PERFORMANCE
# ===============================
def test_tempo_carregamento(driver):
    start_time = time.time()
    driver.get(BASE_URL)
    load_time = time.time() - start_time

    print(f"\n⏱ Tempo de carregamento: {load_time:.2f} segundos")

    # Defina seu limite aceitável
    assert load_time < 4, f"Tempo de carregamento alto: {load_time:.2f}s"


# ===============================
# 2️⃣ TESTE LINKS QUEBRADOS
# ===============================
def test_links_nao_quebrados(driver):
    driver.get(BASE_URL)

    links = driver.find_elements(By.TAG_NAME, "a")

    hrefs = []
    for link in links:
        href = link.get_attribute("href")
        if href and href.startswith("http"):
            hrefs.append(href)

    broken_links = []

    for url in hrefs:
        try:
            response = requests.get(url, timeout=5)
            if response.status_code >= 400:
                broken_links.append((url, response.status_code))
        except:
            broken_links.append((url, "Erro de conexão"))

    assert len(broken_links) == 0, f"Links quebrados: {broken_links}"


# ===============================
# 3️⃣ TESTE RESPONSIVO MOBILE
# ===============================
def test_responsividade_mobile():
    mobile_emulation = {
        "deviceMetrics": {"width": 375, "height": 812, "pixelRatio": 3},
        "userAgent": "Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X)"
    }

    options = webdriver.ChromeOptions()
    options.add_experimental_option("mobileEmulation", mobile_emulation)

    driver_mobile = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver_mobile.get(BASE_URL)
    time.sleep(2)

    assert driver_mobile.title != ""

    driver_mobile.quit()



# 🔥 COLE A FUNÇÃO AQUI EMBAIXO
def test_botoes_funcionam(driver):
    driver.get(BASE_URL)
    wait_page_loaded(driver)

    wait = WebDriverWait(driver, 20)

    botoes = driver.find_elements(By.XPATH, "//button | //a")

    assert len(botoes) > 0, "Nenhum botão encontrado na página"

    botoes_com_problema = []

    for botao in botoes:

        if not botao.is_displayed():
            continue

        texto = botao.text.strip()

        url_antes = driver.current_url
        html_antes = driver.page_source

        try:
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", botao)
            time.sleep(0.5)
            driver.execute_script("arguments[0].click();", botao)
            time.sleep(2)

        except Exception:
            botoes_com_problema.append(f"{texto} → Não clicável")
            continue

        url_depois = driver.current_url
        html_depois = driver.page_source

        if url_antes == url_depois and html_antes == html_depois:
            botoes_com_problema.append(f"{texto} → Não executa ação")

        driver.get(BASE_URL)
        wait_page_loaded(driver)

    if botoes_com_problema:
        print("\nBotões com problema:")
        for erro in botoes_com_problema:
            print("-", erro)

    assert len(botoes_com_problema) == 0, f"Botões com falha: {botoes_com_problema}"


def test_formulario_site_funciona(driver):
    driver.get(BASE_URL)
    wait_page_loaded(driver)

    wait = WebDriverWait(driver, 20)

    formularios = driver.find_elements(By.TAG_NAME, "form")

    if not formularios:
        print("Nenhum formulário encontrado na página principal")
        assert True
        return

    form = formularios[0]
    inputs = form.find_elements(By.TAG_NAME, "input")

    assert len(inputs) > 0, "Formulário existe mas não possui campos"

    erros = []

    for campo in inputs:
        if not campo.is_displayed():
            continue

        tipo = campo.get_attribute("type")

        try:
            if tipo == "text":
                campo.clear()
                campo.send_keys("Teste Automacao")

            elif tipo == "email":
                campo.clear()
                campo.send_keys("teste@email.com")

            elif tipo == "tel":
                campo.clear()
                campo.send_keys("88999999999")

        except Exception:
            erros.append(f"Campo tipo {tipo} não interagível")

    if erros:
        print("\nErros encontrados:")
        for e in erros:
            print("-", e)

    assert len(erros) == 0

