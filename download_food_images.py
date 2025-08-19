#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Download food images for restaurant website
Uses Unsplash API for high-quality food images
"""

import requests
import os
from pathlib import Path

# Lista de pratos brasileiros com termos de busca otimizados
food_images = {
    "bisteca": "https://images.unsplash.com/photo-1546964124-0cce4602d3c3?w=400&h=300&fit=crop",
    "toscana": "https://images.unsplash.com/photo-1565299624946-b28f40a0ca4b?w=400&h=300&fit=crop",
    "figado": "https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=400&h=300&fit=crop",
    "carne_moida": "https://images.unsplash.com/photo-1559847844-5315695dadae?w=400&h=300&fit=crop",
    "pernil": "https://images.unsplash.com/photo-1544025162-d76694265947?w=400&h=300&fit=crop",
    "ovo": "https://images.unsplash.com/photo-1525351484163-7529414344d8?w=400&h=300&fit=crop",
    "frango_parmegiana": "https://images.unsplash.com/photo-1632778149955-ebefff7f16a0?w=400&h=300&fit=crop",
    "frango_milanesa": "https://images.unsplash.com/photo-1565557623262-b51c40a0ca4b?w=400&h=300&fit=crop",
    "feijoada": "https://images.unsplash.com/photo-1511690743698-d9d85f2fbf38?w=400&h=300&fit=crop",
    "frango_molho": "https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?w=400&h=300&fit=crop",
    "batata_frita": "https://images.unsplash.com/photo-1573080496219-b6f5b5b5a7b7?w=400&h=300&fit=crop",
    "salada": "https://images.unsplash.com/photo-1512621776951-a4b65f5e8c66?w=400&h=300&fit=crop",
    "queijo": "https://images.unsplash.com/photo-1486297678162-eb2a07bcbc28?w=400&h=300&fit=crop",
    "bacon": "https://images.unsplash.com/photo-1525351484163-7529414344d8?w=400&h=300&fit=crop",
    "suco_de_laranja": "https://images.unsplash.com/photo-1613478223719-2ab7c0d848e0?w=400&h=300&fit=crop"
}

def download_images():
    """Download all food images to local folder"""
    output_dir = "images"
    Path(output_dir).mkdir(exist_ok=True)
    
    print("Baixando imagens dos pratos...")
    
    for name, url in food_images.items():
        try:
            response = requests.get(url, stream=True)
            response.raise_for_status()
            
            filename = f"{name}.jpg"
            filepath = os.path.join(output_dir, filename)
            
            with open(filepath, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
                    
            print(f"✓ {filename}")
            
        except Exception as e:
            print(f"✗ Erro ao baixar {name}: {e}")
    
    print(f"\nImagens salvas na pasta: {output_dir}")

if __name__ == "__main__":
    download_images()
