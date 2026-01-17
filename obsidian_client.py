"""
Cliente Python para interagir com o Obsidian.
Permite operações via sistema de arquivos e URI scheme.
"""

import os
import subprocess
import platform
from pathlib import Path
from typing import Optional, List, Dict
import re


class ObsidianClient:
    """Cliente para interagir com um vault do Obsidian."""
    
    def __init__(self, vault_path: str):
        """
        Inicializa o cliente com o caminho do vault.
        
        Args:
            vault_path: Caminho absoluto ou relativo para o vault do Obsidian
        """
        self.vault_path = Path(vault_path).expanduser().resolve()
        if not self.vault_path.exists():
            raise ValueError(f"Vault path não existe: {self.vault_path}")
        if not self.vault_path.is_dir():
            raise ValueError(f"Vault path não é um diretório: {self.vault_path}")
    
    def _get_note_path(self, note_name: str) -> Path:
        """Converte nome da nota para caminho do arquivo."""
        # Remove extensão se presente
        # if note_name.endswith('.md'):
        #     note_name = note_name[:-3]
        
        # Substitui espaços e caracteres especiais
        # note_name = note_name.replace(' ', '%20')
        
        return self.vault_path / f"{note_name}.md"
    
    def read_note(self, note_name: str) -> Optional[str]:
        """
        Lê o conteúdo de uma nota.
        
        Args:
            note_name: Nome da nota (com ou sem extensão .md)
            
        Returns:
            Conteúdo da nota como string, ou None se não existir
        """
        note_path = self._get_note_path(note_name)
        if not note_path.exists():
            return None
        
        try:
            with open(note_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            raise IOError(f"Erro ao ler nota {note_name}: {e}")
    
    def create_note(self, note_name: str, content: str, tags: Optional[List[str]] = None) -> bool:
        """
        Cria uma nova nota no vault.
        
        Args:
            note_name: Nome da nota (sem extensão .md)
            content: Conteúdo da nota em markdown
            tags: Lista opcional de tags
            
        Returns:
            True se criada com sucesso, False se já existir
        """
        note_path = self._get_note_path(note_name)
        
        if note_path.exists():
            return False
        
        # Adiciona tags ao conteúdo se fornecidas
        if tags:
            tags_str = ' '.join([f"#{tag}" if not tag.startswith('#') else tag for tag in tags])
            content = f"{tags_str}\n\n{content}"
        
        try:
            with open(note_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        except Exception as e:
            raise IOError(f"Erro ao criar nota {note_name}: {e}")
    
    def update_note(self, note_name: str, content: str) -> bool:
        """
        Atualiza o conteúdo de uma nota existente.
        
        Args:
            note_name: Nome da nota (com ou sem extensão .md)
            content: Novo conteúdo da nota
            
        Returns:
            True se atualizada com sucesso, False se não existir
        """
        note_path = self._get_note_path(note_name)
        
        if not note_path.exists():
            return False
        
        try:
            with open(note_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        except Exception as e:
            raise IOError(f"Erro ao atualizar nota {note_name}: {e}")
    
    def list_notes(self, recursive: bool = True) -> List[str]:
        """
        Lista todas as notas do vault.
        
        Args:
            recursive: Se True, busca recursivamente em subdiretórios
            
        Returns:
            Lista de nomes de notas (sem extensão .md)
        """
        notes = []
        pattern = "**/*.md" if recursive else "*.md"
        
        for note_path in self.vault_path.glob(pattern):
            if note_path.is_file():
                # Remove extensão e caminho do vault
                relative_path = note_path.relative_to(self.vault_path)
                note_name = str(relative_path.with_suffix(''))
                notes.append(note_name)
        
        return sorted(notes)
    
    def search_notes(self, query: str, case_sensitive: bool = False) -> List[str]:
        """
        Busca notas por conteúdo.
        
        Args:
            query: Texto a buscar
            case_sensitive: Se a busca é case-sensitive
            
        Returns:
            Lista de nomes de notas que contêm o texto
        """
        matching_notes = []
        notes = self.list_notes()
        
        flags = 0 if case_sensitive else re.IGNORECASE
        
        for note_name in notes:
            content = self.read_note(note_name)
            if content and re.search(query, content, flags):
                matching_notes.append(note_name)
        
        return matching_notes
    
    def open_note(self, note_name: str) -> bool:
        """
        Abre uma nota no Obsidian usando URI scheme.
        
        Args:
            note_name: Nome da nota (com ou sem extensão .md)
            
        Returns:
            True se o comando foi executado com sucesso
        """
        # Remove extensão se presente
        if note_name.endswith('.md'):
            note_name = note_name[:-3]
        
        # URI scheme do Obsidian: obsidian://open?vault=VAULT_NAME&file=NOTE_NAME
        vault_name = self.vault_path.name
        uri = f"obsidian://open?vault={vault_name}&file={note_name}"
        
        try:
            system = platform.system()
            if system == "Windows":
                subprocess.Popen(['start', uri], shell=True)
            elif system == "Darwin":  # macOS
                subprocess.Popen(['open', uri])
            else:  # Linux
                subprocess.Popen(['xdg-open', uri])
            return True
        except Exception as e:
            print(f"Erro ao abrir nota no Obsidian: {e}")
            return False
    
    def create_link(self, from_note: str, to_note: str, link_text: Optional[str] = None) -> bool:
        """
        Cria um link entre duas notas.
        
        Args:
            from_note: Nome da nota de origem
            to_note: Nome da nota de destino
            link_text: Texto opcional do link (padrão: nome da nota destino)
            
        Returns:
            True se o link foi criado com sucesso
        """
        content = self.read_note(from_note)
        if content is None:
            return False
        
        # Remove extensão do nome da nota destino
        if to_note.endswith('.md'):
            to_note = to_note[:-3]
        
        # Cria o link no formato markdown do Obsidian
        link_text = link_text or to_note
        link = f"[[{to_note}|{link_text}]]"
        
        # Adiciona o link ao final do conteúdo
        new_content = content.rstrip() + f"\n\n{link}"
        
        return self.update_note(from_note, new_content)
    
    def get_note_metadata(self, note_name: str) -> Dict:
        """
        Extrai metadados de uma nota (frontmatter YAML se presente).
        
        Args:
            note_name: Nome da nota
            
        Returns:
            Dicionário com metadados
        """
        content = self.read_note(note_name)
        if not content:
            return {}
        
        metadata = {}
        
        # Procura por frontmatter YAML
        frontmatter_match = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
        if frontmatter_match:
            frontmatter = frontmatter_match.group(1)
            for line in frontmatter.split('\n'):
                if ':' in line:
                    key, value = line.split(':', 1)
                    metadata[key.strip()] = value.strip().strip('"').strip("'")
        
        # Extrai tags
        tags = re.findall(r'#(\w+)', content)
        if tags:
            metadata['tags'] = list(set(tags))
        
        return metadata
