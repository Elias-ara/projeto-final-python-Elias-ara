"""
Sistema de Gerenciamento de Biblioteca
CRUD completo para gerenciar livros
Autores: Elias Miranda
Data: Novembro de 2025
"""

# Lista global para armazenar os livros (lista de dicionários)
biblioteca = []
# Contador para gerar IDs únicos
proximo_id = 1


def cadastrar_livro():
    """
    Função para cadastrar um novo livro no sistema (CREATE)
    Solicita título, autor, ano de publicação e disponibilidade
    """
    global proximo_id
    
    print("\n" + "="*50)
    print("CADASTRAR NOVO LIVRO")
    print("="*50)
    
    # Validação: título não pode ser vazio
    while True:
        titulo = input("Título do livro: ").strip()
        if titulo:
            break
        print("[ERRO] O título não pode estar vazio!")
    
    # Validação: autor não pode ser vazio
    while True:
        autor = input("Autor: ").strip()
        if autor:
            break
        print("[ERRO] O autor não pode estar vazio!")
    
    # Validação: ano deve ser um número válido
    while True:
        try:
            ano = int(input("Ano de publicação: "))
            if 1000 <= ano <= 2025:
                break
            print("[ERRO] Digite um ano válido entre 1000 e 2025!")
        except ValueError:
            print("[ERRO] Digite um número válido!")
    
    # Validação: disponibilidade (sim/não)
    while True:
        disponivel = input("Disponível para empréstimo? (s/n): ").lower().strip()
        if disponivel in ['s', 'n']:
            disponivel = disponivel == 's'
            break
        print("[ERRO] Digite 's' para sim ou 'n' para não!")
    
    # Criar dicionário com os dados do livro
    livro = {
        "id": proximo_id,
        "titulo": titulo,
        "autor": autor,
        "ano": ano,
        "disponivel": disponivel
    }
    
    # Adicionar livro à biblioteca
    biblioteca.append(livro)
    proximo_id += 1
    
    print(f"\n[SUCESSO] Livro '{titulo}' cadastrado com sucesso! (ID: {livro['id']})")
    input("\nPressione ENTER para continuar...")


def listar_livros():
    """
    Função para listar todos os livros cadastrados (READ)
    Exibe informações  de cada livro
    """
    print("\n" + "="*50)
    print("LISTA DE LIVROS CADASTRADOS")
    print("="*50)
    
    if not biblioteca:
        print("\n[AVISO] Nenhum livro cadastrado ainda.")
    else:
        for livro in biblioteca:
            status = "Disponível" if livro["disponivel"] else "Emprestado"
            print(f"\nID: {livro['id']}")
            print(f"Título: {livro['titulo']}")
            print(f"Autor: {livro['autor']}")
            print(f"Ano: {livro['ano']}")
            print(f"Status: {status}")
            print("-" * 50)
        
        print(f"\nTotal de livros: {len(biblioteca)}")
    
    input("\nPressione ENTER para continuar...")


def atualizar_livro():
    """
    Função para atualizar informações de um livro existente (UPDATE)
    Permite editar qualquer campo do livro
    """
    print("\n" + "="*50)
    print("ATUALIZAR LIVRO")
    print("="*50)
    
    if not biblioteca:
        print("\n[AVISO] Nenhum livro cadastrado ainda.")
        input("\nPressione ENTER para continuar...")
        return
    
    # Mostrar livros disponíveis
    print("\nLivros cadastrados:")
    for livro in biblioteca:
        print(f"ID {livro['id']}: {livro['titulo']}")
    
    # Solicitar ID do livro a ser atualizado
    try:
        id_busca = int(input("\nDigite o ID do livro que deseja atualizar: "))
    except ValueError:
        print("[ERRO] ID inválido!")
        input("\nPressione ENTER para continuar...")
        return
    
    # Buscar livro pelo ID
    livro_encontrado = None
    for livro in biblioteca:
        if livro["id"] == id_busca:
            livro_encontrado = livro
            break
    
    if not livro_encontrado:
        print(f"[ERRO] Livro com ID {id_busca} não encontrado!")
        input("\nPressione ENTER para continuar...")
        return
    
    # Exibir informações atuais
    print(f"\nLivro encontrado: {livro_encontrado['titulo']}")
    print("\nO que deseja atualizar?")
    print("1 - Título")
    print("2 - Autor")
    print("3 - Ano de publicação")
    print("4 - Disponibilidade")
    print("5 - Atualizar tudo")
    
    opcao = input("\nEscolha uma opção: ").strip()
    
    if opcao == "1":
        novo_titulo = input(f"Título atual: {livro_encontrado['titulo']}\nNovo título: ").strip()
        if novo_titulo:
            livro_encontrado["titulo"] = novo_titulo
            print("[SUCESSO] Título atualizado!")
    
    elif opcao == "2":
        novo_autor = input(f"Autor atual: {livro_encontrado['autor']}\nNovo autor: ").strip()
        if novo_autor:
            livro_encontrado["autor"] = novo_autor
            print("[SUCESSO] Autor atualizado!")
    
    elif opcao == "3":
        try:
            novo_ano = int(input(f"Ano atual: {livro_encontrado['ano']}\nNovo ano: "))
            if 1000 <= novo_ano <= 2025:
                livro_encontrado["ano"] = novo_ano
                print("[SUCESSO] Ano atualizado!")
            else:
                print("[ERRO] Ano inválido!")
        except ValueError:
            print("[ERRO] Digite um número válido!")
    
    elif opcao == "4":
        nova_disp = input("Disponível? (s/n): ").lower().strip()
        if nova_disp in ['s', 'n']:
            livro_encontrado["disponivel"] = nova_disp == 's'
            print("[SUCESSO] Disponibilidade atualizada!")
    
    elif opcao == "5":
        novo_titulo = input(f"Título atual: {livro_encontrado['titulo']}\nNovo título (ou ENTER para manter): ").strip()
        if novo_titulo:
            livro_encontrado["titulo"] = novo_titulo
        
        novo_autor = input(f"Autor atual: {livro_encontrado['autor']}\nNovo autor (ou ENTER para manter): ").strip()
        if novo_autor:
            livro_encontrado["autor"] = novo_autor
        
        try:
            novo_ano = input(f"Ano atual: {livro_encontrado['ano']}\nNovo ano (ou ENTER para manter): ").strip()
            if novo_ano:
                novo_ano = int(novo_ano)
                if 1000 <= novo_ano <= 2025:
                    livro_encontrado["ano"] = novo_ano
        except ValueError:
            pass
        
        nova_disp = input("Disponível? (s/n ou ENTER para manter): ").lower().strip()
        if nova_disp in ['s', 'n']:
            livro_encontrado["disponivel"] = nova_disp == 's'
        
        print("[SUCESSO] Livro atualizado!")
    
    else:
        print("[ERRO] Opção inválida!")
    
    input("\nPressione ENTER para continuar...")


def remover_livro():
    """
    Função para remover um livro do sistema (DELETE)
    Solicita confirmação antes de excluir
    """
    print("\n" + "="*50)
    print("REMOVER LIVRO")
    print("="*50)
    
    if not biblioteca:
        print("\n[AVISO] Nenhum livro cadastrado ainda.")
        input("\nPressione ENTER para continuar...")
        return
    
    # Mostrar livros disponíveis
    print("\nLivros cadastrados:")
    for livro in biblioteca:
        print(f"ID {livro['id']}: {livro['titulo']}")
    
    # Solicitar ID do livro a ser removido
    try:
        id_busca = int(input("\nDigite o ID do livro que deseja remover: "))
    except ValueError:
        print("[ERRO] ID inválido!")
        input("\nPressione ENTER para continuar...")
        return
    
    # Buscar livro pelo ID
    livro_encontrado = None
    indice = -1
    for i, livro in enumerate(biblioteca):
        if livro["id"] == id_busca:
            livro_encontrado = livro
            indice = i
            break
    
    if not livro_encontrado:
        print(f"[ERRO] Livro com ID {id_busca} não encontrado!")
        input("\nPressione ENTER para continuar...")
        return
    
    # Confirmar remoção
    print(f"\nLivro encontrado: {livro_encontrado['titulo']}")
    print(f"Autor: {livro_encontrado['autor']}")
    
    confirmacao = input("\n[AVISO] Tem certeza que deseja remover este livro? (s/n): ").lower().strip()
    
    if confirmacao == 's':
        biblioteca.pop(indice)
        print(f"\n[SUCESSO] Livro '{livro_encontrado['titulo']}' removido com sucesso!")
    else:
        print("\n[INFO] Remoção cancelada.")
    
    input("\nPressione ENTER para continuar...")


def gerar_relatorio():
    """
    Função para gerar relatório e estatísticas da biblioteca
    Mostra quantidade de livros, disponibilidade, ano médio, etc.
    """
    print("\n" + "="*50)
    print("RELATÓRIO DA BIBLIOTECA")
    print("="*50)
    
    if not biblioteca:
        print("\n[AVISO] Nenhum livro cadastrado ainda.")
        input("\nPressione ENTER para continuar...")
        return
    
    # Estatísticas gerais
    total_livros = len(biblioteca)
    disponiveis = sum(1 for livro in biblioteca if livro["disponivel"])
    emprestados = total_livros - disponiveis
    
    # Calcular ano médio de publicação
    soma_anos = sum(livro["ano"] for livro in biblioteca)
    ano_medio = soma_anos / total_livros if total_livros > 0 else 0
    
    # Encontrar livro mais antigo e mais recente
    livro_mais_antigo = min(biblioteca, key=lambda x: x["ano"])
    livro_mais_recente = max(biblioteca, key=lambda x: x["ano"])
    
    # Contar livros por autor
    autores = {}
    for livro in biblioteca:
        autor = livro["autor"]
        autores[autor] = autores.get(autor, 0) + 1
    
    # Exibir relatório
    print(f"\nTotal de livros cadastrados: {total_livros}")
    print(f"Livros disponíveis: {disponiveis} ({(disponiveis/total_livros*100):.1f}%)")
    print(f"Livros emprestados: {emprestados} ({(emprestados/total_livros*100):.1f}%)")
    print(f"\nAno médio de publicação: {ano_medio:.0f}")
    print(f"Livro mais antigo: {livro_mais_antigo['titulo']} ({livro_mais_antigo['ano']})")
    print(f"Livro mais recente: {livro_mais_recente['titulo']} ({livro_mais_recente['ano']})")
    
    print(f"\nLivros por autor:")
    for autor, quantidade in sorted(autores.items(), key=lambda x: x[1], reverse=True):
        print(f"   - {autor}: {quantidade} livro(s)")
    
    input("\nPressione ENTER para continuar...")


def menu():
    """
    Função principal que exibe o menu e controla o fluxo do programa
    Utiliza estrutura de repetição while para manter o programa rodando
    """
    while True:
        
        print("\n" + "="*50)
        print("SISTEMA DE GERENCIAMENTO DE BIBLIOTECA")
        print("="*50)
        print("\nMENU PRINCIPAL:")
        print("\n1 - Cadastrar novo livro")
        print("2 - Listar todos os livros")
        print("3 - Atualizar informações de um livro")
        print("4 - Remover livro")
        print("5 - Gerar relatório")
        print("6 - Sair do sistema")
        print("\n" + "="*50)
        
        opcao = input("\nEscolha uma opção: ").strip()
        
        # Estrutura condicional para controlar as opções do menu
        if opcao == "1":
            cadastrar_livro()
        
        elif opcao == "2":
            listar_livros()
        
        elif opcao == "3":
            atualizar_livro()
        
        elif opcao == "4":
            remover_livro()
        
        elif opcao == "5":
            gerar_relatorio()
        
        elif opcao == "6":
            print("\nObrigado por usar o Sistema de Gerenciamento de Biblioteca!")
            print("Até logo!\n")
            break
        
        else:
            print("\n[ERRO] Opção inválida! Digite um número de 1 a 6.")
            input("\nPressione ENTER para continuar...")


# Ponto de entrada do programa
if __name__ == "__main__":
    print("\nBem-vindo ao Sistema de Gerenciamento de Biblioteca!")
    print("Sistema CRUD completo para gerenciar sua coleção de livros.\n")
    input("Pressione ENTER para começar...")
    menu()
