#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PNGTree Product Scraper
A script to scrape product images and names from PNGTree website
"""

import requests
from bs4 import BeautifulSoup
import os
import json
from urllib.parse import urljoin, urlparse
import time
from pathlib import Path

class PNGTreeScraper:
    def __init__(self, base_url="https://pt.pngtree.com"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        self.products = []
        
    def scrape_products(self, url=None, max_pages=3):
        """Scrape products from PNGTree"""
        if url is None:
            url = self.base_url
            
        print(f"Iniciando scraping de: {url}")
        
        try:
            response = self.session.get(url)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Procurar por containers de produtos (ajustar seletores conforme necessário)
            product_containers = soup.find_all('div', class_=['item', 'product-item', 'card', 'img-box'])
            
            if not product_containers:
                # Tentar outros seletores comuns
                product_containers = soup.find_all('div', attrs={'data-item': True})
                
            if not product_containers:
                product_containers = soup.find_all('li', class_=['item', 'product'])
                
            print(f"Encontrados {len(product_containers)} produtos")
            
            for container in product_containers:
                try:
                    # Extrair nome do produto
                    name_elem = container.find(['h3', 'h4', 'h5', 'p'], class_=['title', 'name', 'item-title'])
                    if not name_elem:
                        name_elem = container.find('a', class_=['title-link'])
                    
                    product_name = name_elem.get_text(strip=True) if name_elem else "Produto sem nome"
                    
                    # Extrair URL da imagem
                    img_elem = container.find('img')
                    if img_elem:
                        img_url = img_elem.get('src') or img_elem.get('data-src') or img_elem.get('data-original')
                        
                        # Garantir que a URL é absoluta
                        if img_url and not img_url.startswith('http'):
                            img_url = urljoin(self.base_url, img_url)
                            
                        if img_url:
                            self.products.append({
                                'name': product_name,
                                'image_url': img_url,
                                'local_filename': None
                            })
                            
                except Exception as e:
                    print(f"Erro ao processar produto: {e}")
                    continue
                    
        except requests.RequestException as e:
            print(f"Erro ao acessar a página: {e}")
            
    def download_images(self, output_dir="images"):
        """Download all product images to the specified directory"""
        if not self.products:
            print("Nenhum produto encontrado para baixar imagens")
            return
            
        # Criar diretório se não existir
        Path(output_dir).mkdir(exist_ok=True)
        
        print(f"Baixando {len(self.products)} imagens...")
        
        for i, product in enumerate(self.products):
            try:
                img_url = product['image_url']
                response = self.session.get(img_url, stream=True)
                response.raise_for_status()
                
                # Gerar nome de arquivo único
                ext = os.path.splitext(urlparse(img_url).path)[1] or '.jpg'
                filename = f"product_{i+1:03d}{ext}"
                filepath = os.path.join(output_dir, filename)
                
                # Salvar imagem
                with open(filepath, 'wb') as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        f.write(chunk)
                        
                product['local_filename'] = filename
                print(f"Baixada: {filename}")
                
                # Pequena pausa para não sobrecarregar o servidor
                time.sleep(0.5)
                
            except Exception as e:
                print(f"Erro ao baixar imagem {i+1}: {e}")
                continue
                
    def generate_html(self, output_file="galeria_produtos.html"):
        """Generate HTML file with Tailwind CSS for responsive layout"""
        
        html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Galeria de Produtos - PNGTree</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        .product-card {{
            transition: transform 0.3s ease;
        }}
        .product-card:hover {{
            transform: translateY(-5px);
        }}
    </style>
</head>
<body class="bg-gray-100">
    <div class="container mx-auto px-4 py-8">
        <header class="text-center mb-12">
            <h1 class="text-4xl font-bold text-gray-800 mb-4">Galeria de Produtos</h1>
            <p class="text-gray-600">Produtos extraídos do PNGTree</p>
        </header>
        
        <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
"""

        for product in self.products:
            if product['local_filename']:
                html_content += f"""
            <div class="product-card bg-white rounded-lg shadow-md overflow-hidden">
                <img src="images/{product['local_filename']}" 
                     alt="{product['name']}" 
                     class="w-full h-48 object-cover">
                <div class="p-4">
                    <h3 class="text-lg font-semibold text-gray-800 mb-2">{product['name']}</h3>
                    <p class="text-sm text-gray-600">Produto do PNGTree</p>
                </div>
            </div>
"""

        html_content += """
        </div>
        
        <footer class="text-center mt-12 py-8">
            <p class="text-gray-600">© 2024 - Dados extraídos do PNGTree</p>
        </footer>
    </div>
</body>
</html>
"""

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
            
        print(f"Arquivo HTML gerado: {output_file}")

def main():
    """Função principal"""
    scraper = PNGTreeScraper()
    
    # URL específica (pode ser alterada pelo usuário)
    url = "https://pt.pngtree.com/free-vectors"
    
    print("=== PNGTree Scraper ===")
    print("Iniciando scraping...")
    
    # Scraping
    scraper.scrape_products(url)
    
    if scraper.products:
        print(f"Encontrados {len(scraper.products)} produtos")
        
        # Baixar imagens
        scraper.download_images()
        
        # Gerar HTML
        scraper.generate_html()
        
        # Salvar dados em JSON (opcional)
        with open('produtos.json', 'w', encoding='utf-8') as f:
            json.dump(scraper.products, f, ensure_ascii=False, indent=2)
            
        print("\nProcesso concluído!")
        print("- Imagens salvas na pasta 'images/'")
        print("- Arquivo HTML gerado: galeria_produtos.html")
        print("- Dados salvos em: produtos.json")
    else:
        print("Nenhum produto encontrado.")

if __name__ == "__main__":
    main()
