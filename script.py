#!/usr/bin/env python3
"""
Script para remover arquivos com ':Zone.Identifier' no nome
Útil para limpar arquivos de metadados do Windows
"""

import os
import sys
from pathlib import Path

def remove_zone_identifier_files(root_path='.', dry_run=True):
    """
    Remove arquivos que contêm ':Zone.Identifier' no nome
    
    Args:
        root_path: Caminho raiz para começar a busca (padrão: diretório atual)
        dry_run: Se True, apenas mostra o que seria removido sem deletar
    """
    removed_count = 0
    errors = []
    
    print(f"{'[MODO DE TESTE]' if dry_run else '[MODO DE REMOÇÃO]'}")
    print(f"Procurando arquivos Zone.Identifier em: {os.path.abspath(root_path)}\n")
    
    # Percorre recursivamente todas as pastas
    for dirpath, dirnames, filenames in os.walk(root_path):
        for filename in filenames:
            # Verifica se o arquivo contém ':Zone.Identifier' no nome
            if ':Zone.Identifier' in filename:
                file_path = os.path.join(dirpath, filename)
                
                try:
                    if dry_run:
                        print(f"[SERIA REMOVIDO] {file_path}")
                    else:
                        os.remove(file_path)
                        print(f"[REMOVIDO] {file_path}")
                    
                    removed_count += 1
                    
                except PermissionError:
                    error_msg = f"Erro: Sem permissão para remover {file_path}"
                    print(error_msg)
                    errors.append(error_msg)
                    
                except Exception as e:
                    error_msg = f"Erro ao remover {file_path}: {str(e)}"
                    print(error_msg)
                    errors.append(error_msg)
    
    # Sumário
    print(f"\n{'=' * 60}")
    if dry_run:
        print(f"Total de arquivos que SERIAM removidos: {removed_count}")
        print("\nPara realmente remover os arquivos, execute:")
        print("python script.py --remove")
    else:
        print(f"Total de arquivos removidos: {removed_count}")
    
    if errors:
        print(f"\nErros encontrados: {len(errors)}")
        
    return removed_count, errors


def main():
    # Verifica argumentos da linha de comando
    dry_run = True
    root_path = '.'
    
    if len(sys.argv) > 1:
        if '--remove' in sys.argv or '-r' in sys.argv:
            dry_run = False
            print("ATENÇÃO: Os arquivos serão PERMANENTEMENTE removidos!")
            response = input("Tem certeza que deseja continuar? (sim/não): ")
            if response.lower() not in ['sim', 's', 'yes', 'y']:
                print("Operação cancelada.")
                return
        
        if '--help' in sys.argv or '-h' in sys.argv:
            print("Uso: python script.py [opções] [caminho]")
            print("\nOpções:")
            print("  --remove, -r    Remove os arquivos (padrão: apenas mostra)")
            print("  --help, -h      Mostra esta mensagem")
            print("\nExemplos:")
            print("  python script.py                    # Teste no diretório atual")
            print("  python script.py --remove           # Remove no diretório atual")
            print("  python script.py /caminho/pasta     # Teste em pasta específica")
            return
        
        # Se o último argumento não é uma flag, assume como caminho
        if not sys.argv[-1].startswith('-'):
            root_path = sys.argv[-1]
    
    # Verifica se o caminho existe
    if not os.path.exists(root_path):
        print(f"Erro: O caminho '{root_path}' não existe!")
        return
    
    # Executa a remoção
    remove_zone_identifier_files(root_path, dry_run)


if __name__ == "__main__":
    main()
