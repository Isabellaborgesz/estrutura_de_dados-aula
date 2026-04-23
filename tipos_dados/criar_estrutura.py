#DADOS ESTRUTURADOS
#CRIACAO DE ARQUIVOS ESTRUTURADOS

#pip install pandas
#pip install

import pandas as pd
import openpyxl

dados_planilha = {
    "nome": ["isabella", "Gustavo", "Jose antonio", "maria", "rodrigo"],
    "idade": [18, 20, 56, 79, 80],
    "cidade":["sao paulo", "sao carlos", "tocantis", "maua", "jau"]
}

df_planilha = pd.DataFrame(dados_planilha)
print(df_planilha)

with pd.ExcelWriter("dadosestruturados.xlsx") as writer:
    df_planilha.to_excel(writer, sheet_name="Planilha Estruturada", index=False)
