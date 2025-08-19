# PNGTree Product Scraper

Script Python para extrair produtos (imagens e nomes) do site PNGTree e gerar uma galeria HTML responsiva.

## 📋 Pré-requisitos

- Python 3.7 ou superior
- pip (gerenciador de pacotes Python)

## 🚀 Instalação

1. **Instalar dependências:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Ou instalar manualmente:**
   ```bash
   pip install beautifulsoup4 requests lxml
   ```

## 🎯 Como Usar

### Método 1: Executar diretamente
```bash
python scraper.py
```

### Método 2: Usar com URL específica
Edite a variável `url` no arquivo `scraper.py`:

```python
url = "https://pt.pngtree.com/free-vectors"  # Altere para a página desejada
```

### Método 3: Usar como módulo
```python
from scraper import PNGTreeScraper

scraper = PNGTreeScraper()
scraper.scrape_products("https://pt.pngtree.com/free-vectors")
scraper.download_images()
scraper.generate_html()
```

## 📁 Estrutura de Arquivos

```
├── scraper.py          # Script principal
├── requirements.txt    # Dependências
├── images/            # Pasta onde as imagens serão salvas
├── galeria_produtos.html # Arquivo HTML gerado
└── produtos.json      # Dados em formato JSON
```

## ⚙️ Configuração

### Personalizar URL
Altere a URL no arquivo `scraper.py`:

```python
# URL específica de produtos
url = "https://pt.pngtree.com/free-vectors"

# Ou página de busca
url = "https://pt.pngtree.com/so/flower"
```

### Limitar número de páginas
Edite o parâmetro `max_pages` na função `scrape_products`.

### Modificar layout HTML
Edite a função `generate_html()` para personalizar o layout.

## 🛡️ Observações Importantes

1. **Respeite os termos de serviço** do PNGTree
2. **Não faça muitas requisições** simultâneas
3. **Use para fins educacionais** ou com permissão
4. **Verifique robots.txt** do site antes de usar

## 🐛 Solução de Problemas

### Erro de conexão
- Verifique sua conexão com a internet
- Tente usar um User-Agent diferente

### Imagens não baixam
- Verifique se as URLs das imagens são válidas
- Algumas imagens podem estar protegidas por CORS

### HTML não gera
- Verifique se há produtos na lista
- Confirme se a pasta 'images' existe

## 📞 Suporte

Para problemas ou dúvidas, abra uma issue no repositório ou entre em contato.
