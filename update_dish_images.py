#!/usr/bin/env python3
"""
Script para baixar e atualizar imagens dos pratos usando a API do Pexels
com base nos nomes dos pratos existentes
"""

import requests
import os
import json

# Configurações da API
API_KEY = 'feTJXwnpYSNTABGoWUqLugcUsJNUx1wvueIpERmkYlHF4UNbAQvW5SL3'

# Lista de pratos com seus nomes em português
DISHES = [
    'bacon',
    'batata_frita',
    'carne_moida',
    'feijoada',
    'figado',
    'frango_molho',
    'ovo',
    'pernil'
]

# URL base da API do Pexels
PEXELS_API_URL = 'https://api.pexels.com/v1/search'

def search_image_for_dish(dish_name):
    """Busca uma imagem específica para um prato"""
    headers = {
        'Authorization': API_KEY
    }
    
    # Traduz nomes de pratos para termos de busca em inglês com foco em pratos montados de restaurante
    search_terms = {
        'bacon': 'bacon plated dish',
        'batata_frita': 'french fries plated',
        'carne_moida': 'ground beef plated dish',
        'feijoada': 'feijoada plated dish',
        'figado': 'liver plated dish',
        'frango_molho': 'chicken with sauce plated',
        'ovo': 'egg plated dish',
        'pernil': 'pork shoulder plated dish'
    }
    
    search_term = search_terms.get(dish_name, dish_name)
    
    params = {
        'query': search_term,
        'per_page': 1,  # Apenas uma imagem por prato
        'orientation': 'landscape'
    }
    
    try:
        response = requests.get(PEXELS_API_URL, headers=headers, params=params)
        
        if response.status_code == 200:
            data = response.json()
            if data.get('photos'):
                return data['photos'][0]['src']['original']
            else:
                print(f"Nenhuma imagem encontrada para: {dish_name}")
                return None
        else:
            print(f"Erro na API para {dish_name}: Status code {response.status_code}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"Erro ao buscar imagem para {dish_name}: {e}")
        return None

def download_image(url, filename):
    """Baixa uma imagem da URL especificada"""
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()
        
        with open(filename, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        print(f"✅ Imagem atualizada: {filename}")
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Erro ao baixar imagem {filename}: {e}")
        return False

def main():
    """Função principal para atualizar imagens dos pratos"""
    print("=== Atualizando Imagens dos Pratos ===")
    print(f"Total de pratos: {len(DISHES)}")
    
    # Verifica se a pasta images existe
    if not os.path.exists('images'):
        os.makedirs('images')
        print("📁 Pasta 'images' criada")
    
    # Contador de sucessos
    updated_count = 0
    
    for dish_name in DISHES:
        print(f"\n🔍 Buscando imagem para: {dish_name}")
        
        # Busca imagem no Pexels
        image_url = search_image_for_dish(dish_name)
        
        if image_url:
            # Define o nome do arquivo mantendo a extensão original
            filename = f"images/{dish_name}.jpg"
            
            # Baixa e salva a nova imagem
            if download_image(image_url, filename):
                updated_count += 1
        else:
            print(f"⚠️  Pulando {dish_name} - imagem não encontrada")
    
    print(f"\n🎉 Atualização concluída!")
    print(f"✅ Imagens atualizadas: {updated_count}/{len(DISHES)}")
    print(f"📂 Pasta: {os.path.abspath('images')}")

if __name__ == "__main__":
    main()
