# -*- coding: utf-8 -*-
"""
Uma lista de compras interativa e simples executada no terminal.
"""

def mostrar_menu():
    """Exibe o menu de opções para o usuário."""
    print("\nOpções:")
    print("1. Adicionar item")
    print("2. Remover item")
    print("3. Ver lista")
    print("4. Limpar lista")
    print("5. Sair")

def adicionar_item(lista):
    """Adiciona um item à lista de compras."""
    item = input("Qual item você deseja adicionar: ")
    if item:
        lista.append(item)
        print(f"'{item}' foi adicionado à lista.")
    else:
        print("Nenhum item inserido.")

def remover_item(lista):
    """Remove um item da lista pelo seu número."""
    if not lista:
        print("A lista está vazia, não há itens para remover.")
        return

    ver_lista(lista)
    try:
        num_item = int(input("Digite o número do item que você deseja remover: "))
        if 1 <= num_item <= len(lista):
            item_removido = lista.pop(num_item - 1)
            print(f"'{item_removido}' foi removido da lista.")
        else:
            print("Número do item inválido.")
    except ValueError:
        print("Entrada inválida. Por favor, digite um número.")

def ver_lista(lista):
    """Exibe os itens na lista de compras."""
    print("\n--- Sua Lista de Compras ---")
    if not lista:
        print("A lista está vazia.")
    else:
        for i, item in enumerate(lista):
            print(f"{i + 1}. {item}")

def limpar_lista(lista):
    """Remove todos os itens da lista de compras."""
    if not lista:
        print("A lista já está vazia.")
        return

    confirmacao = input("Tem certeza de que deseja limpar toda a lista? (s/n): ").lower()
    if confirmacao == 's':
        lista.clear()
        print("A lista de compras foi limpa.")
    else:
        print("A operação de limpeza foi cancelada.")

def main():
    """Função principal que executa o loop do programa."""
    lista_de_compras = []
    print("--- Bem-vindo à sua Lista de Compras Interativa! ---")

    while True:
        mostrar_menu()
        escolha = input("Digite o número da opção desejada: ")

        if escolha == "1":
            adicionar_item(lista_de_compras)
        elif escolha == "2":
            remover_item(lista_de_compras)
        elif escolha == "3":
            ver_lista(lista_de_compras)
        elif escolha == "4":
            limpar_lista(lista_de_compras)
        elif escolha == "5":
            print("Obrigado por usar a lista de compras. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()