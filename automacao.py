# Automação de Cadastro de Produtos
import pandas as pd
import pyautogui
import time

# Variável Link
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

# Intervalo entre os códigos
pyautogui.PAUSE = 1

# 1. Entrar no sistema da empresa
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.write(link)
pyautogui.press("enter")

# Pausa para carregar o site
time.sleep(3)

# 2. Logar no sistema
pyautogui.click(731, 372)
pyautogui.write("usuariopython@gmail.com")
pyautogui.press("tab")
pyautogui.write("Senha123")
pyautogui.press("tab")
pyautogui.press("enter")

time.sleep(3)

# 3. Abrir banco de dados
tabela = pd.read_csv("produtos.csv")

#4. Cadastrar os produtos
for linha in tabela.index:
    # Código
    pyautogui.click(755, 260)
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")
    # Marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")
    # Tipo
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")
    # Categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")
    # Preço Unitário
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")
    # Custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")
    # Observação
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab")

    pyautogui.press("enter")
    pyautogui.scroll(5000)