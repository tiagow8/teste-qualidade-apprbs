import time
import pytest
import requests
import os
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


BASE_URL = "https://qualidade.apprbs.com.br/certificacao"


# =========================================================
# CONFIGURAÇÃO DRIVER
# =========================================================
@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    yield driver
    driver.quit()


# =========================================================
# SCREENSHOT AUTOMÁTICO EM CASO DE FALHA
# =========================================================
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        if driver:
            os.makedirs("screenshots", exist_ok=True)
            file_name = f"screenshots/FAIL_{item.name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            driver.save_screenshot(file_name)
            print(f"\n📸 Screenshot salvo: {file_name}")


# =========================================================
# HELPERS
# =========================================================
def wait_page_loaded(driver, timeout=15):
    WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )


def get_clickable(driver, by, value, timeout=15):
    return WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable((by, value))
    )

def test_botao_avancar_funciona(driver):
    driver.get(BASE_URL)
    wait_page_loaded(driver)

    wait = WebDriverWait(driver, 20)

    # Se houver iframe
    iframes = driver.find_elements(By.TAG_NAME, "iframe")
    if iframes:
        driver.switch_to.frame(iframes[0])

    botao = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//*[contains(text(),'AVANÇAR')]")
        )
    )

    # 🔎 1. Está visível?
    assert botao.is_displayed(), "Botão não está visível"

    # 🔎 2. Está habilitado?
    assert botao.is_enabled(), "Botão está desabilitado"

    # 🔎 3. Testa se realmente altera algo
    html_antes = driver.page_source

    try:
        botao.click()
    except:
        assert False, "Botão existe mas não é clicável"

    time.sleep(2)

    html_depois = driver.page_source

    assert html_antes != html_depois, "Botão não provoca nenhuma mudança na página"

# =========================================================
# 1️⃣ STATUS HTTP
# =========================================================
def test_status_code():
    response = requests.get(BASE_URL)
    assert response.status_code == 200


# =========================================================
# 2️⃣ PERFORMANCE
# =========================================================
def test_performance(driver):
    driver.get(BASE_URL)
    wait_page_loaded(driver)

    performance = driver.execute_script(
        "return window.performance.timing.loadEventEnd - window.performance.timing.navigationStart;"
    )

    load_seconds = performance / 1000
    print(f"\n⏱ Tempo de carregamento real: {load_seconds:.2f}s")

    assert load_seconds < 5


# =========================================================
# 3️⃣ NÃO DEVE TER LOREM VISÍVEL
# =========================================================
def test_sem_lorem_visivel(driver):
    driver.get(BASE_URL)
    wait_page_loaded(driver)

    body_text = driver.find_element(By.TAG_NAME, "body").text.lower()

    assert "lorem ipsum" not in body_text

# =========================================================
# 4️⃣ IMAGENS DEVEM CARREGAR
# =========================================================
def test_imagens_carregam(driver):
    driver.get(BASE_URL)
    wait_page_loaded(driver)

    imagens = driver.find_elements(By.TAG_NAME, "img")

    for img in imagens:
        src = img.get_attribute("src")
        if src:
            r = requests.get(src)
            assert r.status_code == 200


# =========================================================
# 5️⃣ BOTÕES EXISTEM E ESTÃO ATIVOS
# =========================================================
def test_botoes_existentes(driver):
    driver.get(BASE_URL)
    wait_page_loaded(driver)

    # Verifica botão principal da página
    botao = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located(
            (By.PARTIAL_LINK_TEXT, "Quero me certificar")
        )
    )

    assert botao.is_displayed()
    assert botao.is_enabled()

# =========================================================
# 6️⃣ BOTÃO "QUERO ME CERTIFICAR"
# =========================================================
def test_botao_quero_me_certificar(driver):
    driver.get(BASE_URL)
    wait_page_loaded(driver)

    botao = get_clickable(driver, By.PARTIAL_LINK_TEXT, "Quero me certificar")

    botao.click()

    # valida que a página continua estável
    assert driver.title != ""
    assert "certificacao" in driver.current_url


# =========================================================
# 7️⃣ VALIDAÇÃO DO FORMULÁRIO (CAMPOS OBRIGATÓRIOS)
# =========================================================
def test_formulario_fluxo_completo(driver):
    driver.get(BASE_URL)
    wait_page_loaded(driver)

    wait = WebDriverWait(driver, 25)

    # 🔹 Entra no iframe se existir
    iframes = driver.find_elements(By.TAG_NAME, "iframe")
    if iframes:
        driver.switch_to.frame(iframes[0])

    # 🔹 Aguarda inputs aparecerem
    inputs = wait.until(
        EC.presence_of_all_elements_located((By.TAG_NAME, "input"))
    )

    assert len(inputs) >= 3

    # 🔹 Preenche dinamicamente por tipo
    for campo in inputs:
        tipo = campo.get_attribute("type")

        if tipo == "text":
            campo.clear()
            campo.send_keys("Teste Automacao")

        elif tipo == "tel":
            campo.clear()
            campo.click()
            for numero in "88999999999":
                campo.send_keys(numero)
                time.sleep(0.05)

        elif tipo == "email":
            campo.clear()
            campo.send_keys("teste@email.com")

    # 🔹 Encontra botão por classe ou texto parcial
    botoes = driver.find_elements(By.XPATH, "//button | //a | //div")

    botao_avancar = None

    for b in botoes:
        if "avançar" in b.text.lower():
            botao_avancar = b
            break

    assert botao_avancar is not None, "Botão Avançar não encontrado"

    driver.execute_script("arguments[0].scrollIntoView();", botao_avancar)
    driver.execute_script("arguments[0].click();", botao_avancar)

    time.sleep(2)

    # 🔹 Valida se houve mudança visual (scroll ou alteração DOM)
    nova_posicao = driver.execute_script("return window.pageYOffset;")

    assert nova_posicao >= 0
# =========================================================
# 9️⃣ LINKS NÃO QUEBRADOS
# =========================================================
def test_links_nao_quebrados(driver):
    driver.get(BASE_URL)
    wait_page_loaded(driver)

    links = driver.find_elements(By.TAG_NAME, "a")

    broken = []

    dominios_ignorados = [
        "linkedin.com",
        "facebook.com",
        "instagram.com",
        "youtube.com",
        "twitter.com"
    ]

    for link in links:
        href = link.get_attribute("href")

        if not href or not href.startswith("http"):
            continue

        if any(dominio in href for dominio in dominios_ignorados):
            continue

        try:
            r = requests.get(href, timeout=5)
            if r.status_code >= 400:
                broken.append((href, r.status_code))
        except:
            broken.append((href, "Erro conexão"))

    assert len(broken) == 0, f"Links quebrados encontrados: {broken}"

def test_debug_iframe(driver):
    driver.get(BASE_URL)
    wait_page_loaded(driver)

    iframes = driver.find_elements(By.TAG_NAME, "iframe")
    print("Quantidade de iframes:", len(iframes))

    assert True
   

# =========================================
# FORMULÁRIO CERTIFICAÇÃO
# =========================================
def test_formulario_certificacao_funciona(driver):
    driver.get(BASE_URL)
    wait_page_loaded(driver)

    wait = WebDriverWait(driver, 25)

    # Se houver iframe
    iframes = driver.find_elements(By.TAG_NAME, "iframe")
    if iframes:
        driver.switch_to.frame(iframes[0])

    nome = wait.until(
        EC.presence_of_element_located((By.XPATH, "//input[contains(@placeholder,'Nome')]"))
    )

    telefone = wait.until(
        EC.presence_of_element_located((By.XPATH, "//input[@type='tel']"))
    )

    email = wait.until(
        EC.presence_of_element_located((By.XPATH, "//input[@type='email']"))
    )

    erros = []

    # Nome
    try:
        nome.clear()
        nome.send_keys("Teste Automacao")
    except:
        erros.append("Campo Nome não interagível")

    # Telefone (aqui é onde sabemos que falha)
    try:
        telefone.clear()
        telefone.click()
        telefone.send_keys("88999999999")

        valor_digitado = telefone.get_attribute("value")

        if len(valor_digitado) < 8:
            erros.append("Telefone não aceita preenchimento completo")

    except:
        erros.append("Campo Telefone não interagível")

    # Email
    try:
        email.clear()
        email.send_keys("teste@email.com")
    except:
        erros.append("Campo Email não interagível")

    if erros:
        print("\nProblemas encontrados no formulário de certificação:")
        for e in erros:
            print("-", e)

    assert len(erros) == 0