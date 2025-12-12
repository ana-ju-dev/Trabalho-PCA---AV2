import pandas as pd
from dados import carregar_dados, salvar_dados

def inserir_aluno():
    df = carregar_dados()
    
    #matricula automatica
    if not df.empty:
        nova_matricula = df['Matricula'].max() + 1
    else:
        nova_matricula = 1
        
    print(f"\n--- Cadastrando Aluno (Matricula: {nova_matricula}) ---")
    #pega os dados
    nome = input("Nome: ")
    rua = input("Rua: ")
    numero = input("Numero: ")
    bairro = input("Bairro: ")
    cidade = input("Cidade: ")
    uf = input("UF: ")
    telefone = input("Telefone: ")
    email = input("E-mail: ")
    
    novo_aluno = {
        'Matricula': nova_matricula,
        'Nome': nome,
        'Rua': rua,
        'Numero': numero,
        'Bairro': bairro,
        'Cidade': cidade,
        'UF': uf,
        'Telefone': telefone,
        'Email': email
    }
    
    #adiciona ao DataFrame e salva
    novo_df = pd.DataFrame([novo_aluno])
    df = pd.concat([df, novo_df], ignore_index=True)
    salvar_dados(df)
    print("Aluno cadastrado com sucesso!")

def realizar_edicao(df, index):
    print("\nQual dado deseja editar? (A matricula nao pode ser alterada)") # [cite: 17]
    campos = ['Nome', 'Rua', 'Numero', 'Bairro', 'Cidade', 'UF', 'Telefone', 'Email']
    
    for i, campo in enumerate(campos):
        print(f"{i+1} - {campo}")
    
    try:
        opcao = int(input("Escolha o numero do campo: "))
        if 1 <= opcao <= len(campos):
            campo_escolhido = campos[opcao-1]
            novo_valor = input(f"Digite o novo valor para {campo_escolhido}: ")

            #faz a atualizacao do dado especifico
            df.at[index, campo_escolhido] = novo_valor
            salvar_dados(df)
            print("Dado atualizado com sucesso!")
        else:
            print("Opcao invalida.")
    except ValueError:
        print("Entrada invalida.")

def pesquisar_aluno():
    df = carregar_dados()
    if df.empty:
        print("\nNenhum aluno cadastrado.")
        resultado = df[df['Nome'].str.contains(termo, case=False, na=False)]
        return 

    termo = input("\nDigite o Nome ou a Matricula para pesquisar: ")
    
    #ve se e numero ou nome
    if termo.isdigit():
        resultado = df[df['Matricula'] == int(termo)]
    else:
        #pesquisa sensitiva por maiusculas/minusculas
        resultado = df[df['Nome'].str.contains(termo, case=False, na=False)]
    
    if resultado.empty:
        print("Aluno nao encontrado.")
    else:
        print("\n--- Aluno(s) Encontrado(s) ---")
        for index, row in resultado.iterrows():
            print(f"\nMatricula: {row['Matricula']}")
            print(f"Nome: {row['Nome']}")
            print(f"Endereco: {row['Rua']}, {row['Numero']} - {row['Bairro']}, {row['Cidade']}/{row['UF']}")
            print(f"Contato: {row['Telefone']} | {row['Email']}")
            
            #editar ou remover
            acao = input("\nDeseja (E)ditar, (R)emover ou (N)ada para este aluno? ").upper()
            
            if acao == 'E':
                realizar_edicao(df, index)
                return 
                
            elif acao == 'R':
                confirmar = input("Tem certeza que deseja apagar este registro? (S/N): ").upper()
                if confirmar == 'S':
                    df = df.drop(index)
                    salvar_dados(df)
                    print("Aluno removido com sucesso.")
                    return