import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def setup_driver():
    """Configura o driver do Chrome com opções otimizadas."""
    chrome_options = Options()
    # chrome_options.add_argument("--headless")  # Execute sem interface gráfica (opcional)
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-notifications")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver

def scroll_page(driver):
    """Realiza o scroll automático para carregar conteúdo dinâmico."""
    last_height = driver.execute_script("return document.body.scrollHeight")
    while True:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)  # Espera o conteúdo carregar
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height

def scrape_imdb():
    url = "https://www.imdb.com/chart/moviemeter/?ref_=nv_mv_mpm"
    driver = setup_driver()
    movies_data = []

    try:
        print(f"Acessando: {url}")
        driver.get(url)
        
        # Espera até que a lista de filmes esteja presente
        wait = WebDriverWait(driver, 15)
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, "ipc-metadata-list")))

        print("Realizando scroll para carregar todos os elementos...")
        # IMDb modern interface sometimes lazy loads descriptions or extra info
        # Even if not strict infinite scroll, it's good practice for this project
        scroll_page(driver)

        # Localizando os itens da lista
        movie_items = driver.find_elements(By.CSS_SELECTOR, "li.ipc-metadata-list-summary-item")

        print(f"Encontrados {len(movie_items)} filmes. Extraindo dados...")

        for item in movie_items[:20]:  # Limitando aos 20 primeiros para demonstração rápida
            try:
                title_el = item.find_element(By.CSS_SELECTOR, "h3.ipc-title__text")
                title = title_el.text.split('. ', 1)[-1] if '. ' in title_el.text else title_el.text
                
                rating_el = item.find_elements(By.CSS_SELECTOR, "span.ipc-rating-star--imdb")
                rating = rating_el[0].text.split('\n')[0] if rating_el else "N/A"
                
                # Para a descrição, em alguns casos o IMDb exige clicar ou passar o mouse
                # Mas geralmente há um resumo ou metadados visíveis
                desc_el = item.find_elements(By.CSS_SELECTOR, "div.ipc-html-content-inner-div")
                description = desc_el[0].text if desc_el else "Sem descrição disponível"

                movies_data.append({
                    "Título": title,
                    "Nota": rating,
                    "Descrição": description
                })
                print(f"Extraído: {title}")
            except Exception as e:
                print(f"Erro ao extrair item: {e}")

    finally:
        driver.quit()

    # Salvando em CSV
    if movies_data:
        df = pd.DataFrame(movies_data)
        df.to_csv("filmes_populares.csv", index=False, encoding='utf-8-sig')
        print("\nScraping concluído! Dados salvos em 'filmes_populares.csv'.")
    else:
        print("\nNenhum dado foi extraído.")

if __name__ == "__main__":
    scrape_imdb()
