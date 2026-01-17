# 📝 Obsidian Python Client

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Uma biblioteca Python simples e poderosa para interagir com o Obsidian, permitindo criar, ler, editar e gerenciar notas do seu vault através de código Python. Automatize seu workflow de conhecimento com Python!

## ✨ Funcionalidades

| Funcionalidade | Descrição |
|---------------|-----------|
| 📄 **Criar notas** | Crie novas notas markdown no seu vault com tags e conteúdo formatado |
| 📖 **Ler notas** | Leia o conteúdo completo de notas existentes |
| ✏️ **Editar notas** | Atualize o conteúdo de notas existentes |
| 📋 **Listar notas** | Liste todas as notas do vault (com suporte a subdiretórios) |
| 🔍 **Buscar notas** | Busque notas por conteúdo usando expressões regulares |
| 🚀 **Abrir no Obsidian** | Abra notas diretamente no Obsidian via URI scheme |
| 🔗 **Criar links** | Crie links bidirecionais entre notas automaticamente |
| 🏷️ **Metadados** | Extraia tags, frontmatter YAML e outras informações das notas |

## 🚀 Quick Start

```python
from obsidian_client import ObsidianClient

# Inicialize o cliente com o caminho do seu vault
client = ObsidianClient(r"C:\Users\SeuUsuario\Documents\Obsidian\MeuVault")

# Crie uma nota
client.create_note("Minha Nota", "# Título\n\nConteúdo da nota", tags=["python"])

# Leia a nota
conteudo = client.read_note("Minha Nota")

# Abra no Obsidian
client.open_note("Minha Nota")
```

## 📦 Instalação

### Pré-requisitos

- Python 3.7 ou superior
- Obsidian instalado (opcional, apenas para funcionalidade de abrir notas)

### Passo a Passo

1. **Clone ou baixe este repositório**
   ```bash
   git clone <url-do-repositorio>
   cd obsidian-python
   ```

2. **Crie um ambiente virtual** (recomendado):
   ```bash
   python -m venv .venv
   ```

3. **Ative o ambiente virtual:**
   
   **Windows (PowerShell):**
   ```powershell
   .venv\Scripts\Activate.ps1
   ```
   
   **Windows (CMD):**
   ```cmd
   .venv\Scripts\activate.bat
   ```
   
   **Linux/macOS:**
   ```bash
   source .venv/bin/activate
   ```

4. **Pronto!** Este projeto usa apenas bibliotecas padrão do Python, então não há dependências externas para instalar.

## 📚 Guia de Uso

### Inicializar o Cliente

```python
from obsidian_client import ObsidianClient

# Use o caminho completo do seu vault do Obsidian
vault_path = r"C:\Users\SeuUsuario\Documents\Obsidian\MeuVault"
client = ObsidianClient(vault_path)
```

> **💡 Dica:** No Windows, você pode encontrar o caminho do vault nas configurações do Obsidian (Settings → Files & Links → Default location for new notes).

### Criar uma Nota

```python
content = """# Minha Nota

Este é o conteúdo da minha nota em markdown.

## Seção 1

Algum texto aqui com **formatação**.

## Seção 2

- Item 1
- Item 2
- Item 3
"""

# Cria a nota com tags
sucesso = client.create_note("Minha Nota", content, tags=["python", "obsidian", "automação"])

if sucesso:
    print("Nota criada com sucesso!")
else:
    print("A nota já existe.")
```

### Ler uma Nota

```python
# Lê o conteúdo completo da nota
content = client.read_note("Minha Nota")

if content:
    print(content)
else:
    print("Nota não encontrada.")
```

### Editar uma Nota

```python
# Atualiza o conteúdo de uma nota existente
novo_conteudo = """# Minha Nota Atualizada

Conteúdo atualizado da nota.
"""

sucesso = client.update_note("Minha Nota", novo_conteudo)
```

### Listar Todas as Notas

```python
# Lista todas as notas (incluindo subdiretórios)
todas_notas = client.list_notes()

print(f"Total de notas: {len(todas_notas)}")
for nota in todas_notas:
    print(f"  - {nota}")

# Listar apenas notas na raiz
notas_raiz = client.list_notes(recursive=False)
```

### Buscar Notas

```python
# Busca simples (case-insensitive por padrão)
notas_python = client.search_notes("python")
print(f"Notas contendo 'python': {notas_python}")

# Busca case-sensitive
notas_exatas = client.search_notes("Python", case_sensitive=True)

# Busca com regex
notas_regex = client.search_notes(r"#\w+")  # Encontra todas as tags
```

### Abrir Nota no Obsidian

```python
# Abre a nota diretamente no Obsidian
client.open_note("Minha Nota")

# Funciona mesmo sem a extensão .md
client.open_note("Minha Nota.md")  # Também funciona
```

### Criar Links entre Notas

```python
# Cria um link de "Nota A" para "Nota B"
client.create_link("Nota A", "Nota B", "Veja também: Nota B")

# Link simples (usa o nome da nota como texto)
client.create_link("Nota A", "Nota B")
```

### Obter Metadados

```python
# Extrai tags, frontmatter e outras informações
metadata = client.get_note_metadata("Minha Nota")
print(metadata)
# Exemplo de saída: {'tags': ['python', 'obsidian'], 'title': 'Minha Nota', ...}
```

## 💡 Casos de Uso

### 1. Automação de Criação de Notas

```python
# Criar notas a partir de uma lista
notas = [
    ("Tarefa 1", "Conteúdo da tarefa 1", ["tarefas"]),
    ("Tarefa 2", "Conteúdo da tarefa 2", ["tarefas"]),
    ("Ideia 1", "Conteúdo da ideia 1", ["ideias"]),
]

for nome, conteudo, tags in notas:
    client.create_note(nome, conteudo, tags=tags)
```

### 2. Backup e Sincronização

```python
# Ler todas as notas e fazer backup
import json
from datetime import datetime

backup = {
    "data": datetime.now().isoformat(),
    "notas": {}
}

for nota in client.list_notes():
    conteudo = client.read_note(nota)
    backup["notas"][nota] = conteudo

with open("backup.json", "w", encoding="utf-8") as f:
    json.dump(backup, f, ensure_ascii=False, indent=2)
```

### 3. Análise de Tags

```python
# Analisar quais tags são mais usadas
from collections import Counter

todas_tags = []
for nota in client.list_notes():
    metadata = client.get_note_metadata(nota)
    if 'tags' in metadata:
        todas_tags.extend(metadata['tags'])

tags_mais_usadas = Counter(todas_tags).most_common(10)
print("Top 10 tags mais usadas:")
for tag, count in tags_mais_usadas:
    print(f"  #{tag}: {count} vezes")
```

### 4. Criar Índice Automático

```python
# Criar uma nota índice com links para todas as notas
indice = "# Índice de Notas\n\n"
for nota in sorted(client.list_notes()):
    indice += f"- [[{nota}]]\n"

client.create_note("Índice", indice, tags=["índice", "automático"])
```

## 🎯 Exemplo Completo

Execute o arquivo `main.py` para ver uma demonstração interativa completa:

```bash
python main.py
```

O script demonstra:
- ✅ Inicialização do cliente
- ✅ Criação de notas com tags
- ✅ Leitura de notas
- ✅ Listagem de todas as notas
- ✅ Busca por conteúdo
- ✅ Criação de links entre notas
- ✅ Abertura de notas no Obsidian
- ✅ Extração de metadados

## 📖 API Reference

### `ObsidianClient(vault_path: str)`

Inicializa o cliente com o caminho do vault.

**Parâmetros:**
- `vault_path` (str): Caminho absoluto ou relativo para o vault do Obsidian

**Raises:**
- `ValueError`: Se o caminho não existir ou não for um diretório

### Métodos Principais

#### `create_note(note_name: str, content: str, tags: Optional[List[str]] = None) -> bool`

Cria uma nova nota no vault.

**Retorna:** `True` se criada com sucesso, `False` se já existir

#### `read_note(note_name: str) -> Optional[str]`

Lê o conteúdo de uma nota.

**Retorna:** Conteúdo da nota como string, ou `None` se não existir

#### `update_note(note_name: str, content: str) -> bool`

Atualiza o conteúdo de uma nota existente.

**Retorna:** `True` se atualizada com sucesso, `False` se não existir

#### `list_notes(recursive: bool = True) -> List[str]`

Lista todas as notas do vault.

**Parâmetros:**
- `recursive` (bool): Se `True`, busca recursivamente em subdiretórios

#### `search_notes(query: str, case_sensitive: bool = False) -> List[str]`

Busca notas por conteúdo usando expressões regulares.

**Parâmetros:**
- `query` (str): Texto ou regex a buscar
- `case_sensitive` (bool): Se a busca é case-sensitive

#### `open_note(note_name: str) -> bool`

Abre uma nota no Obsidian usando URI scheme.

**Retorna:** `True` se o comando foi executado com sucesso

#### `create_link(from_note: str, to_note: str, link_text: Optional[str] = None) -> bool`

Cria um link entre duas notas no formato `[[nota|texto]]`.

**Parâmetros:**
- `from_note` (str): Nome da nota de origem
- `to_note` (str): Nome da nota de destino
- `link_text` (str, opcional): Texto do link (padrão: nome da nota destino)

#### `get_note_metadata(note_name: str) -> Dict`

Extrai metadados de uma nota (tags, frontmatter YAML).

**Retorna:** Dicionário com metadados extraídos

## 📁 Estrutura do Projeto

```
obsidian-python/
├── obsidian_client.py  # Classe principal ObsidianClient
├── main.py             # Exemplo de uso e demonstração
├── requirements.txt    # Dependências (usa apenas stdlib)
├── README.md           # Documentação completa
└── .gitignore          # Arquivos a ignorar no git
```

## ⚠️ Notas Importantes

- **Caminho do Vault:** Deve ser o caminho completo da pasta do vault do Obsidian
- **Nomes de Notas:** Podem incluir espaços e caracteres especiais (serão tratados automaticamente)
- **URI Scheme:** A funcionalidade de abrir notas requer que o Obsidian esteja instalado e configurado para aceitar URI schemes
- **Tags:** São automaticamente detectadas no formato `#tag` no conteúdo das notas
- **Encoding:** Todas as operações de arquivo usam UTF-8

## 🔧 Troubleshooting

### Erro: "Vault path não existe"

Certifique-se de que o caminho do vault está correto e que o diretório existe.

```python
# Verifique o caminho antes de inicializar
import os
vault_path = r"C:\Users\SeuUsuario\Documents\Obsidian\MeuVault"
if os.path.exists(vault_path):
    client = ObsidianClient(vault_path)
else:
    print(f"Caminho não encontrado: {vault_path}")
```

### Erro ao abrir nota no Obsidian

- Verifique se o Obsidian está instalado
- No Windows, certifique-se de que o protocolo `obsidian://` está registrado
- Tente abrir manualmente uma nota no Obsidian primeiro para verificar a configuração

### Notas não são encontradas

- Verifique se as notas estão no formato `.md`
- Use `list_notes()` para ver todas as notas disponíveis
- Certifique-se de usar o nome correto (com ou sem extensão `.md`)

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se livre para:

- 🐛 Reportar bugs
- 💡 Sugerir novas funcionalidades
- 📝 Melhorar a documentação
- 🔧 Enviar pull requests

## 📄 Licença

Este projeto é de código aberto e está disponível para uso livre sob a licença MIT.

## 🙏 Agradecimentos

Criado para facilitar a automação e integração do Obsidian com Python. Esperamos que seja útil para sua jornada de conhecimento!

---

**⭐ Se este projeto foi útil para você, considere dar uma estrela no repositório!**
