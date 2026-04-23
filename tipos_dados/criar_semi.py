#DADOS SEMI ESTRUTURADOS
#JSON


import pandas as pd

dados_json = {
    "nome": ["isabella", "Gustavo", "Jose antonio", "maria", "rodrigo"],
    "idade": [18, 20, 56, 79, 80],
    "cidade":["sao paulo", "sao carlos", "tocantis", "maua", "jau"]
}

df_json = pd.DataFrame(dados_json)

df_json.to_json("dadosSemi.json", orient="records", lines=False)