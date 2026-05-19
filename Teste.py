from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

opcoes = Options()
opcoes.add_experimental_option("detach", True)

servico = Service(ChromeDriverManager().install())

navegador = webdriver.Chrome(service=servico, options=opcoes)

navegador.get("https://www.google.com")

navegador.get("https://dlp.hashtagtreinamentos.com/python/minicurso/minicurso-automacao/inscricao?curso=python&origemurl=hashtag_yt_org_minipython_8AMNaVt0z_M")
time.sleep(0.15)

navegador.find_element('xpath', '/html/body/div[1]/div[1]/div/div[1]/a').click()
time.sleep(0.30)

navegador.find_element('xpath', '//*[@id="firstname"]').send_keys("Vitoria Santos")
time.sleep(0.30)

navegador.find_element('xpath', '//*[@id="email"]').send_keys("vitoriasantos@gmail.com")
time.sleep(0.30)

navegador.find_element('xpath', '//*[@id="phone"]').send_keys("91 991560759")
time.sleep(0.30)

navegador.find_element('xpath', '//*[@id="_form_1925_submit"]').click()
time.sleep(0.30)

navegador.find_element('xpath','//*[@id="botao-minicurso"]').click()
