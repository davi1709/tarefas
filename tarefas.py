tarefas = []  # Lista que guarda todas as tarefas


def adicionar_tarefa():
    nome = input("Nome da tarefa: ")
    descricao = input("Descrição: ")
    prioridade = input("Prioridade (Alta/Média/Baixa): ")
    categoria = input("Categoria: ")
    
    tarefa = {
        "nome": nome,
        "descricao": descricao,
        "prioridade": prioridade,
        "categoria": categoria,
        "concluida": False
    }
    
    tarefas.append(tarefa)
    print("Tarefa adicionada com sucesso!\n")


def listar_tarefas():
    if not tarefas:
        print("Nenhuma tarefa cadastrada.\n")
        return
    
    for i, t in enumerate(tarefas, start=1):
        status = "✅" if t["concluida"] else "❌"
        print(f"{i}. {t['nome']} [{t['prioridade']}] ({t['categoria']}) {status}")
    print()


def marcar_concluida():
    listar_tarefas()
    escolha = int(input("Digite o número da tarefa que concluiu: "))
    if 1 <= escolha <= len(tarefas):
        tarefas[escolha - 1]["concluida"] = True
        print("Tarefa marcada como concluída!\n")
    else:
        print("Número inválido!\n")


def listar_por_prioridade():
    prioridade = input("Qual prioridade deseja filtrar (Alta/Média/Baixa)? ")
    filtradas = [t for t in tarefas if t["prioridade"].lower() == prioridade.lower()]
    if not filtradas:
        print("Nenhuma tarefa encontrada com essa prioridade.\n")
        return
    for t in filtradas:
        status = "✅" if t["concluida"] else "❌"
        print(f"{t['nome']} [{t['prioridade']}] ({t['categoria']}) {status}")
    print()


def listar_por_categoria():
    categoria = input("Qual categoria deseja filtrar? ")
    filtradas = [t for t in tarefas if t["categoria"].lower() == categoria.lower()]
    if not filtradas:
        print("Nenhuma tarefa encontrada nessa categoria.\n")
        return
    for t in filtradas:
        status = "✅" if t["concluida"] else "❌"
        print(f"{t['nome']} [{t['prioridade']}] ({t['categoria']}) {status}")
    print()


def menu():
    while True:
        print("=== Gerenciador de Tarefas ===")
        print("1 - Adicionar tarefa")
        print("2 - Listar tarefas")
        print("3 - Marcar tarefa como concluída")
        print("4 - Listar por prioridade")
        print("5 - Listar por categoria")
        print("6 - Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            adicionar_tarefa()
        elif opcao == "2":
            listar_tarefas()
        elif opcao == "3":
            marcar_concluida()
        elif opcao == "4":
            listar_por_prioridade()
        elif opcao == "5":
            listar_por_categoria()
        elif opcao == "6":
            print("Saindo...")
            break
        else:
            print("Opção inválida!\n")


# Rodar o programa
if __name__ == "__main__":
    menu()