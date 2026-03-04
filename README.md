<h1 align="center" style="font-weight: bold;">Automação de Produtos (RPA)</h1>

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
[![PRs Welcome](https://camo.githubusercontent.com/9f7e5545529be47a15e7ce5a8c995e9ff221d14e9f9d194bfc9e3b0e127f30e0/68747470733a2f2f696d672e736869656c64732e696f2f62616467652f5052732d77656c636f6d652d677265656e3f7374796c653d666f722d7468652d6261646765)](http://makeapullrequest.com)

<p align="center">
  <b>Eu fiz esse projeto a partir de um estudo sobre automação com Python. Nele eu fiz um código em Python que autonomiza um trabalho repetitivo que exigiria horas de trabalho manual. Um exemplo, como mostrado no código, seria um registro de produtos no sistema da empresa.</b>
</p>

## Sumário
  
- [Instalação](#instalacao)
- [Aplicação](#aplicacao)
- [O que eu aprendi neste projeto](#aprendi)
- [Dicas](#dicas)
- [Contribuição](#contribuicao)
  
</details>

<h2 id="instalacao">Instalação</h2>

<h3>Instalando Python</h3>

Tenha certeza de ter o Python instalado no seu sistema. Visite https://www.python.org/downloads para acessar.

<h3>Instruções</h3>

1. Clone o repositório git:

```bash
$ git clone https://github.com/novalosf/automacao-produtos.git
```

2. Navegue para o repositório clonado:

```bahs
$ cd automacao-produtos
```

3. Faça a instalação do `requirements.txt`:

```bahs
$ python -m pip install -r requirements.txt
```

<h2 id="aplicacao">Aplicação</h2>

Essa automação funciona para um site específico, que tem como único objetivo ser usado para esses testes. Por isso, no código você vai ver uma sequência ordenada de códigos do **PyAutoGUI**, que por sua vez abre o chrome, digita o link e faz o preenchimento dos campos daquele site com os produtos do arquivo `produtos.csv`.

Para executar:

```bash
python automacao.py
```

Se seu monitor for 1920x1080, o código funcionará perfeitamente e irá começar a registrar os produtos do arquivo `produtos.csv` automaticamente.

<h3>Caso ocorra dele errar o click no campo do e-mail, siga essas instruções:</h3>

1. Com o site aberto no seu PC, execute o script `auxiliar.py` e certifique-se que em 10 segundos você esteja com o cursor do mouse posicionado no campo do email.

2. Após isso, copie as coordenadas x e y, abra o script `automacao.py`, encontre e cole-as na seguinte linha:

```bash
pyautogui.click(731, 372)
```

3. Após isso execute o arquivo novemente para automar seus produtos.

<h2 id="aprendi">🧠 O que eu aprendi neste projeto</h2>

- Manipulação de DataFrames com a biblioteca **Pandas**.
- Lógica de repetição (`for loops`) aplicada a processos do mundo real.
- Automação de interface com **PyAutoGUI**.
- Importância do gerenciamento de tempo (`sleep` e `PAUSE`) em automação para evitar erros de sincronia.

<h2 id="dicas">💡 Dicas</h2>

Caso queira aplicar essa automação para alguma tarefa, tanto pessoal, quanto profissional, sinta-se a vontade para alterar as linhas seguindo a lógica para adaptar a automação para outros sites.

**Lembre-se sempre de ter o arquivo com seus produtos na mesma pasta dos scripts.**

<h2 id="contribuicao">⭐ Contribuição</h2>

**Se estiverem interessados em sugerir novas ideias, ou sugestões sintam-se livres para contribuir!**

```bash
git clone https://github.com/NovaLosf/automacao.git
```

```bash
git checkout -b feature/NAME
```

1. Siga os padrões de commit.

2. Abra uma solicitação de pull explicando o problema resolvido ou o recurso criado!