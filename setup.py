#!/usr/bin/env python3
"""
Setup script for PNGTree Product Scraper
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    print("📦 Instalando dependências...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependências instaladas com sucesso!")
    except subprocess.CalledProcessError:
        print("❌ Erro ao instalar dependências")
        return False
    return True

def create_directories():
    """Create necessary directories"""
    directories = ['images']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✅ Pasta '{directory}' criada")
        else:
            print(f"✅ Pasta '{directory}' já existe")

def main():
    print("🚀 Configurando PNGTree Product Scraper...\n")
    
    # Instalar dependências
    if not install_requirements():
        sys.exit(1)
    
    # Criar diretórios
    create_directories()
    
    print("\n🎉 Configuração concluída!")
    print("\nPróximos passos:")
    print("1. Execute: python test_installation.py")
    print("2. Execute: python scraper.py")
    print("\nPara mais informações, leia: README_SCRAPER.md")

if __name__ == "__main__":
    main()
