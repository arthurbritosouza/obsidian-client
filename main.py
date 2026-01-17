"""
Exemplo de uso do ObsidianClient.
Demonstra as principais funcionalidades da biblioteca.
"""

from obsidian_client import ObsidianClient
import os


def main():
    """Demonstração das funcionalidades do ObsidianClient."""
    
    # Configuração do vault
    # Substitua pelo caminho do seu vault do Obsidian
    vault_path = "C:\Users\Arthur\Dropbox\DriveSave".strip()
    
    # if not vault_path:
    #     print("Caminho do vault não fornecido. Usando exemplo...")
    #     # Exemplo: você pode definir um caminho padrão aqui
    #     # vault_path = r"C:\Users\SeuUsuario\Documents\Obsidian\MeuVault"
    #     return
    
    try:
        # Inicializa o cliente
        print(f"\nInicializando cliente para vault: {vault_path}")
        client = ObsidianClient(vault_path)
        print("✓ Cliente inicializado com sucesso!\n")
        
        # Exemplo 1: Criar uma nova nota
        print("=" * 50)
        print("Exemplo 1: Criando uma nova nota")
        print("=" * 50)
        
        note_name = "PPP"
        content = """# Nota Criada via Python

Esta é uma nota de exemplo criada usando o ObsidianClient.

## Funcionalidades

- Criar notas
- Ler notas
- Editar notas
- Abrir no Obsidian

## Tags

#python #obsidian #automação
"""
        
        if client.create_note(note_name, content, tags=["python", "teste"]):
            print(f"✓ Nota '{note_name}' criada com sucesso!")
        else:
            print(f"⚠ Nota '{note_name}' já existe.")
        
        # Exemplo 2: Ler uma nota
        print("\n" + "=" * 50)
        print("Exemplo 2: Lendo uma nota")
        print("=" * 50)
        
        content = client.read_note(note_name)
        if content:
            print(f"✓ Conteúdo da nota '{note_name}':")
            print("-" * 50)
            print(content[:200] + "..." if len(content) > 200 else content)
            print("-" * 50)
        else:
            print(f"✗ Nota '{note_name}' não encontrada.")
        
        # Exemplo 3: Listar todas as notas
        print("\n" + "=" * 50)
        print("Exemplo 3: Listando todas as notas")
        print("=" * 50)
        
        notes = client.list_notes()
        print(f"✓ Encontradas {len(notes)} notas no vault:")
        for i, note in enumerate(notes[:10], 1):  # Mostra apenas as 10 primeiras
            print(f"  {i}. {note}")
        if len(notes) > 10:
            print(f"  ... e mais {len(notes) - 10} notas")
        
        # Exemplo 4: Buscar notas
        print("\n" + "=" * 50)
        print("Exemplo 4: Buscando notas")
        print("=" * 50)
        
        search_query = "python"
        matching_notes = client.search_notes(search_query)
        print(f"✓ Notas contendo '{search_query}':")
        for note in matching_notes[:5]:  # Mostra apenas as 5 primeiras
            print(f"  - {note}")
        
        # Exemplo 5: Criar link entre notas
        print("\n" + "=" * 50)
        print("Exemplo 5: Criando link entre notas")
        print("=" * 50)
        
        # Cria uma segunda nota
        note2_name = "Nota Linkada"
        note2_content = "# Nota Linkada\n\nEsta nota será linkada da primeira nota."
        client.create_note(note2_name, note2_content)
        
        # Cria o link
        if client.create_link(note_name, note2_name, "Veja também esta nota"):
            print(f"✓ Link criado de '{note_name}' para '{note2_name}'")
        
        # Exemplo 6: Abrir nota no Obsidian
        print("\n" + "=" * 50)
        print("Exemplo 6: Abrindo nota no Obsidian")
        print("=" * 50)
        
        open_choice = input(f"Deseja abrir a nota '{note_name}' no Obsidian? (s/n): ").strip().lower()
        if open_choice == 's':
            if client.open_note(note_name):
                print(f"✓ Comando para abrir '{note_name}' no Obsidian executado!")
            else:
                print(f"✗ Erro ao abrir nota no Obsidian.")
        
        # Exemplo 7: Obter metadados
        print("\n" + "=" * 50)
        print("Exemplo 7: Obtendo metadados da nota")
        print("=" * 50)
        
        metadata = client.get_note_metadata(note_name)
        if metadata:
            print(f"✓ Metadados da nota '{note_name}':")
            for key, value in metadata.items():
                print(f"  {key}: {value}")
        
        print("\n" + "=" * 50)
        print("Demonstração concluída!")
        print("=" * 50)
        
    except ValueError as e:
        print(f"✗ Erro: {e}")
    except Exception as e:
        print(f"✗ Erro inesperado: {e}")


if __name__ == "__main__":
    main()
