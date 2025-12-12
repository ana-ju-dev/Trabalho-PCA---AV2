from funcoes import inserir_aluno, pesquisar_aluno

def menu():
    while True:
        print("\n=== SISTEMA DE GESTÃO DE ALUNOS ===")
        print("1 - INSERIR")
        print("2 - PESQUISAR (Editar/Remover)")
        print("3 - SAIR")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            inserir_aluno()
        elif opcao == '2':
            pesquisar_aluno()
        elif opcao == '3':
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()