#!/usr/bin/env python3
"""
Test script to verify all dependencies are installed correctly
"""

import sys

def test_dependencies():
    """Test if all required dependencies are installed"""
    missing = []
    
    try:
        import requests
        print("✅ requests está instalado")
    except ImportError:
        missing.append("requests")
        
    try:
        from bs4 import BeautifulSoup
        print("✅ beautifulsoup4 está instalado")
    except ImportError:
        missing.append("beautifulsoup4")
        
    try:
        import lxml
        print("✅ lxml está instalado")
    except ImportError:
        missing.append("lxml")
    
    if missing:
        print(f"\n❌ Pacotes faltando: {', '.join(missing)}")
        print("Instale com: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ Todos os pacotes estão instalados!")
        return True

def test_images_folder():
    """Test if images folder exists"""
    import os
    if not os.path.exists('images'):
        os.makedirs('images')
        print("✅ Pasta 'images' criada")
    else:
        print("✅ Pasta 'images' já existe")

if __name__ == "__main__":
    print("=== Teste de Instalação ===\n")
    
    if test_dependencies():
        test_images_folder()
        print("\n🎉 Sistema pronto para uso!")
        print("Execute: python scraper.py")
    else:
        print("\n⚠️  Por favor, instale as dependências antes de continuar.")
        sys.exit(1)
