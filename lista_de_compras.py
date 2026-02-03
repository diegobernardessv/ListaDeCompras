# -*- coding: utf-8 -*-
"""
Uma lista de compras interativa e simples executada no terminal.
Este script permite ao usuário criar e gerenciar uma lista de compras.
As funcionalidades incluem adicionar, remover, visualizar e limpar a lista.
A lista pode ser salva em um arquivo JSON para persistir entre as sessões.
"""
import json
from typing import List

class ListaDeCompras:
    """Classe que representa e gerencia uma lista de compras."""

    def __init__(self, nome_arquivo: str = "lista_de_compras.json"):
        """Inicializa a lista de compras, carregando-a de um arquivo se existir."""
        self.itens: List[str] = []
        self.nome_arquivo = nome_arquivo
        self.carregar_lista()

    def adicionar_item(self):
        """Adiciona um item à lista."""
        item = input("Qual item você deseja adicionar: ")
        if item:
            self.itens.append(item)
            print(f"'{item}' foi adicionado à lista.")
            self.salvar_lista()
        else:
            print("Nenhum item inserido.")

    def remover_item(self):
        """Remove um item da lista pelo seu número."""
        if not self.itens:
            print("A lista está vazia, não há itens para remover.")
            return

        self.ver_lista()
        try:
            num_item = int(input("Digite o número do item a ser removido: "))
            if 1 <= num_item <= len(self.itens):
                item_removido = self.itens.pop(num_item - 1)
                print(f"'{item_removido}' foi removido.")
                self.salvar_lista()
            else:
                print("Número do item inválido.")
        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")

    def ver_lista(self):
        """Exibe os itens na lista."""
        print("\n--- Sua Lista de Compras ---")
        if not self.itens:
            print("A lista está vazia.")
        else:
            for i, item in enumerate(self.itens, 1):
                print(f"{i}. {item}")

    def limpar_lista(self):
        """Remove todos os itens da lista."""
        if not self.itens:
            print("A lista já está vazia.")
            return

        confirmacao = input("Tem certeza de que deseja limpar a lista? (s/n): ").lower()
        if confirmacao == 's':
            self.itens.clear()
            print("A lista foi limpa.")
            self.salvar_lista()
        else:
            print("Operação de limpeza cancelada.")

    def salvar_lista(self):
        """Salva a lista de compras em um arquivo JSON."""
        with open(self.nome_arquivo, 'w', encoding='utf-8') as f:
            json.dump(self.itens, f, ensure_ascii=False, indent=4)

    def carregar_lista(self):
        """Carrega a lista de compras de um arquivo JSON, se existir."""
        try:
            with open(self.nome_arquivo, 'r', encoding='utf-8') as f:
                self.itens = json.load(f)
                print("Lista de compras carregada.")
        except FileNotFoundError:
            print("Nenhuma lista de compras encontrada. Uma nova será criada.")
        except json.JSONDecodeError:
            print("Erro ao ler o arquivo da lista. Uma nova lista será criada.")

def mostrar_menu():
    """Exibe o menu de opções."""
    print("\n--- Menu ---")
    print("1. Adicionar item")
    print("2. Remover item")
    print("3. Ver lista")
    print("4. Limpar lista")
    print("5. Sair")

def main():
    """Função principal que executa o programa."""
    lista = ListaDeCompras()
    print("--- Bem-vindo à sua Lista de Compras Interativa! ---")

    while True:
        mostrar_menu()
        escolha = input("Digite o número da opção desejada: ")

        if escolha == '1':
            lista.adicionar_item()
        elif escolha == '2':
            lista.remover_item()
        elif escolha == '3':
            lista.ver_lista()
        elif escolha == '4':
            lista.limpar_lista()
        elif escolha == '5':
            print("Obrigado por usar a lista. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
