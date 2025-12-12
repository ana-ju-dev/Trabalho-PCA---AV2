import pandas as pd
import os

#dados ficaram salvos aqui
ARQUIVO_DADOS = 'alunos.csv'

def carregar_dados():
    if os.path.exists(ARQUIVO_DADOS):
        try:
            return pd.read_csv(ARQUIVO_DADOS)
        except:
            #se for comprometido, cria vazio
            return pd.DataFrame(columns=['Matricula', 'Nome', 'Rua', 'Numero', 'Bairro', 'Cidade', 'UF', 'Telefone', 'Email'])
    else:
        #se o arquivo não existir, cria a estrutura vazia
        return pd.DataFrame(columns=['Matricula', 'Nome', 'Rua', 'Numero', 'Bairro', 'Cidade', 'UF', 'Telefone', 'Email'])

def salvar_dados(df):
    df.to_csv(ARQUIVO_DADOS, index=False)