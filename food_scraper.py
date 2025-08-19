#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Food Image Scraper for Restaurant Website
Scrapes food images from PNGTree specifically for restaurant dishes
"""

import requests
from bs4 import BeautifulSoup
import os
import json
from urllib.parse import urljoin, urlparse
import time
from pathlib import Path

class FoodImageScraper:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        self.food_images = []
        
    def scrape_food_images(self, search_terms=None, max_images=20):
        """Scrape food images from PNGTree"""
        if search_terms is None:
            search_terms = [
                "comida brasileira",
                "prato feijoada",
                "bisteca grelhada",
                "linguiça toscana",
                "figado acebolado",
                "carne moída",
                "pernil assado",
                "frango parmegiana",
                "frango milanesa",
                "batata frita",
                "salada verde",
                "queijo derretido",
                "bacon crocante"
            ]
        
        print("Iniciando busca por imagens de comida...")
        
        for term in search_terms:
            try:
                # Construir URL de busca
                search_url = f"https://pt.pngtree.com/so/{term.replace(' ', '-')}"
                print(f"Buscando: {term}")
                
                response = self.session.get(search_url)
                response.raise_for_status()
                
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Procurar imagens de comida
                image_containers = soup.find_all('div', class_=['item', 'img-box', 'element-item'])
                
                for container in image_containers[:3]:  # Limitar a 3 imagens por termo
                    try:
                        img_elem = container.find('img')
                        if img_elem:
                            img_url = img_elem.get('src') or img_elem.get('data-src')
                            if img_url and not img_url.startswith('http'):
                                img_url = urljoin("https://pt.pngtree.com", img_url)
                            
                            if img_url:
                                # Extrair nome do prato
                                title_elem = container.find(['h3', 'h4', 'a'], class_=['title', 'name'])
                                dish_name = title_elem.get_text(strip=True) if title_elem else term
                                
                                self.food_images.append({
                                    'search_term': term,
                                    'dish_name': dish_name,
                                    'image_url': img_url,
                                    'local_filename': None
                                })
                                
                    except Exception as e:
                        print(f"Erro ao processar imagem: {e}")
                        continue
                        
                time.sleep(1)  # Pausa entre buscas
                
            except Exception as e:
                print(f"Erro ao buscar '{term}': {e}")
                continue
                
        print(f"Encontradas {len(self.food_images)} imagens de comida")
        
    def download_food_images(self, output_dir="images"):
        """Download food images to the specified directory"""
        if not self.food_images:
            print("Nenhuma imagem de comida encontrada")
            return
            
        Path(output_dir).mkdir(exist_ok=True)
        
        print("Baixando imagens de comida...")
        
        for i, food in enumerate(self.food_images):
            try:
                response = self.session.get(food['image_url'], stream=True)
                response.raise_for_status()
                
                # Gerar nome de arquivo baseado no prato
                ext = os.path.splitext(urlparse(food['image_url']).path)[1] or '.jpg'
                filename = f"food_{i+1:03d}_{food['search_term'].replace(' ', '_')}{ext}"
                filepath = os.path.join(output_dir, filename)
                
                with open(filepath, 'wb') as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        f.write(chunk)
                        
                food['local_filename'] = filename
                print(f"Baixada: {filename}")
                
                time.sleep(0.5)
                
            except Exception as e:
                print(f"Erro ao baixar imagem {i+1}: {e}")
                continue
                
    def update_restaurant_menu(self):
        """Update the restaurant menu with scraped food images"""
        # Criar mapeamento de pratos para imagens
        dish_mapping = {
            "Bisteca": "bisteca",
            "Toscana": "linguica_toscana",
            "Fígado acebolado": "figado_acebolado",
            "Carne moída": "carne_moida",
            "Pernil": "pernil_assado",
            "Frango à parmegiana": "frango_parmegiana",
            "Frango à milanesa": "frango_milanesa",
            "Feijoada": "feijoada",
            "Batata Frita": "batata_frita",
            "Salada": "salada_verde",
            "Queijo Extra": "queijo_derretido",
            "Bacon": "bacon_crocante"
        }
        
        # Criar novo array de produtos com imagens locais
        updated_products = []
        
        for product in [
            { nome: "Bisteca", preco: 20.00 },
            { nome: "Toscana", preco: 20.00 },
            { nome: "Fígado acebolado", preco: 20.00 },
            { nome: "Carne moída", preco: 20.00 },
            { nome: "Pernil", preco: 20.00 },
            { nome: "Frango à parmegiana", preco: 20.00 },
            { nome: "Frango à milanesa", preco: 20.00 },
            { nome: "Feijoada", preco: 20.00 }
        ]:
            # Procurar imagem correspondente
            image_filename = None
            for food in self.food_images:
                if any(keyword in food['search_term'].lower() for keyword in dish_mapping.get(product['nome'], '').split('_')):
                    image_filename = food['local_filename']
                    break
            
            # Se não encontrar, usar imagem padrão
            if not image_filename and self.food_images:
                image_filename = self.food_images[0]['local_filename']
            
            updated_products.append({
                **product,
                'imagem': f'images/{image_filename}' if image_filename else 'https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=300&h=200&fit=crop'
            })
        
        # Salvar novo array de produtos
        with open('produtos_atualizados.json', 'w', encoding='utf-8') as f:
            json.dump(updated_products, f, ensure_ascii=False, indent=2)
            
        print("Menu atualizado com imagens locais")
        return updated_products

def main():
    """Função principal para restaurante"""
    scraper = FoodImageScraper()
    
    print("=== Food Image Scraper - Restaurante ===")
    
    # Buscar imagens de comida
    scraper.scrape_food_images()
    
    if scraper.food_images:
        # Baixar imagens
        scraper.download_food_images()
        
        # Atualizar menu do restaurante
        updated_menu = scraper.update_restaurant_menu()
        
        print(f"\n✅ Processo concluído!")
        print(f"- {len(scraper.food_images)} imagens baixadas")
        print(f"- Menu atualizado com imagens locais")
        print(f"- Arquivo gerado: produtos_atualizados.json")
        
        # Instruções para integração
        print("\n📋 Próximos passos:")
        print("1. Abra script.js")
        print("2. Substitua as URLs das imagens pelos caminhos locais")
        print("3. Atualize o array 'produtos' com as novas imagens")
        
    else:
        print("Nenhuma imagem de comida encontrada")

if __name__ == "__main__":
    main()
