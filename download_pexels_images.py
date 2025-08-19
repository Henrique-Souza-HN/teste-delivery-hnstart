#!/usr/bin/env python3
"""
Script para buscar e baixar imagens da API do Pexels
"""

import requests
import os
import json

# Configurações da API
API_KEY = 'feTJXwnpYSNTABGoWUqLugcUsJNUx1wvueIpERmkYlHF4UNbAQvW5SL3'
SEARCH_QUERY = 'food'  # Tema das imagens a serem buscadas
IMAGES_PER_PAGE = 10  # Número de imagens para baixar

# URL base da API do Pexels
PEXELS_API_URL = 'https://api.pexels.com/v1/search'

def create_images_folder():
    """Cria a pasta 'images' se não existir"""
    if not os.path.exists('images'):
        os.makedirs('images')
        print("Pasta 'images' criada com sucesso!")

def search_images(query, per_page):
    """Busca imagens na API do Pexels"""
    headers = {
        'Authorization': API_KEY
    }
    
    params = {
        'query': query,
        'per_page': per_page,
        'orientation': 'landscape'  # Opcional: define orientação das imagens
    }
    
    try:
        response = requests.get(PEXELS_API_URL, headers=headers, params=params)
        
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Erro na API: Status code {response.status_code}")
            print(f"Resposta: {response.text}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"Erro ao fazer requisição: {e}")
        return None

def download_image(url, filename):
    """Baixa uma imagem da URL especificada"""
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()
        
        with open(filename, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        print(f"Imagem baixada: {filename}")
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"Erro ao baixar imagem {filename}: {e}")
        return False

def main():
    """Função principal do script"""
    print("=== Script de Download de Imagens do Pexels ===")
    print(f"Query de busca: {SEARCH_QUERY}")
    print(f"Quantidade de imagens: {IMAGES_PER_PAGE}")
    
    # Verifica se a API KEY foi configurada
    if API_KEY == 'SUA_API_KEY_AQUI':
        print("\n⚠️  AVISO: Você precisa configurar sua API KEY do Pexels!")
        print("Obtenha sua chave em: https://www.pexels.com/api/")
        print("E substitua 'SUA_API_KEY_AQUI' no topo do script.")
        return
    
    # Cria pasta de imagens
    create_images_folder()
    
    # Busca imagens na API
    print("\nBuscando imagens...")
    data = search_images(SEARCH_QUERY, IMAGES_PER_PAGE)
    
    if not data or 'photos' not in data:
        print("Nenhuma imagem encontrada ou erro na resposta da API")
        return
    
    # Baixa cada imagem
    print(f"\nEncontradas {len(data['photos'])} imagens. Iniciando download...\n")
    
    for i, photo in enumerate(data['photos'], 1):
        # Pega a URL da imagem original
        image_url = photo.get('src', {}).get('original')
        if not image_url:
            print(f"Imagem {i}: URL original não encontrada")
            continue
        
        # Define o nome do arquivo
        filename = f"images/image_{i}.jpg"
        
        # Baixa a imagem
        download_image(image_url, filename)
    
    print("\n=== Download concluído! ===")
    print(f"Imagens salvas na pasta: {os.path.abspath('images')}")

if __name__ == "__main__":
    main()
