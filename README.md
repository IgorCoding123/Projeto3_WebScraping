# 🎬 Scraper de Filmes Dinâmicos com Selenium

E aí! 👋 Esse aqui é o meu terceiro projeto da trilha de Web Scraping. Dessa vez, resolvi subir o nível e encarar sites que carregam conteúdo com JavaScript (aqueles que você rola a página e as coisas aparecem do nada, sabe?).

## 🎯 Por que eu fiz esse projeto?
O desafio era sair do básico (Requests + BeautifulSoup) e aprender a controlar um navegador de verdade. Escolhi o **IMDb** porque a interface deles é moderna e exige que a gente saiba lidar com o tempo de carregamento dos elementos.

## 🧠 O que eu aprendi de novo:
- **Selenium na prática:** Não é só abrir o site, tem que saber esperar o botão aparecer.
- **Scroll Infinito:** Fiz um script que rola a página sozinho até o final pra garantir que nenhum dado fique de fora.
- **Explicit Waits:** Aprendi que colocar `time.sleep()` fixo é furada; o segredo é o `WebDriverWait`.
- **Tratamento de Dados:** Pegar o texto sujo do HTML e transformar num CSV limpinho pra usar no Excel ou Pandas.

## 🛠️ O que usei:
- **Python** (claro!)
- **Selenium** (o motor principal)
- **WebDriver Manager** (pra não ter que ficar baixando driver de navegador toda hora)
- **Pandas** (pra salvar tudo bonitinho em CSV)

## 🚀 Como testar no seu PC:

1. Clone o repositório:
   ```bash
   git clone https://github.com/IgorCoding123/Projeto3_WebScraping.git
   ```
2. Instale as bibliotecas:
   ```bash
   pip install -r requirements.txt
   ```
3. Rode o script:
   ```bash
   python scraper.py
   ```

## 💥 O "Pulo do Gato"
O diferencial aqui foi o **scroll dinâmico**. O script monitora o tamanho da página e só para de rolar quando vê que não tem mais nada novo pra carregar. Isso garante que a extração pegue a lista completa de filmes populares.

Fiquei bem feliz com o resultado! Se tiver alguma sugestão de como deixar o código mais limpo, me avisa! 🚀
