# Importando bibliotecas
import pandas as pd
import matplotlib.pyplot as plt

# Realizando a leitura do arquivo
df = pd.read_csv('https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-01-21/spotify_songs.csv')

# Fazendo uma cópia dos dados
data = df.copy()

print(data.info())

# Desafio 2 — Compreendendo o repertório de músicas mais populares da cantora Billie Eilish. E se eu separasse entre 2 grupos, grupos com maior e menor valencia para entender a diferença de popularidade?
#Nível intermediário
#Gráfico de dispersão (Scatter Plot)

#Problema:

#Realizando a selecão das colunas do DataFrame
selecao_colunas = ['track_name', 'track_id', 'track_artist', 'track_popularity', 'valence']
base_dados = df[selecao_colunas]


#Removendo dados duplicados
base_dados = base_dados.drop_duplicates(subset='track_id')

filtro_billie_eilish = base_dados[base_dados["track_artist"] == "Billie Eilish"]

filtro_billie_eilish_mais_pop = filtro_billie_eilish.sort_values(by='track_popularity', ascending=False).head(5)
filtro_billie_eilish_menos_pop = filtro_billie_eilish.sort_values(by='track_popularity', ascending=True).head(5)


print(filtro_billie_eilish)
print(filtro_billie_eilish_mais_pop)
print(filtro_billie_eilish_menos_pop)

mais_pop = filtro_billie_eilish_mais_pop
menos_pop = filtro_billie_eilish_menos_pop

plt.figure(figsize=(8, 5))

# Plotando o Grupo x
plt.scatter(
    menos_pop['valence'],
    menos_pop['track_popularity'],
    c='royalblue',
    s=80,
    alpha=0.7,
    edgecolors='black',
    label='Baixa popularidade'
)

# Plotando o Grupo y
plt.scatter(
    mais_pop['valence'],
    mais_pop['track_popularity'],
    c='tomato',
    s=120,
    marker='^',
    alpha=0.7,
    edgecolors='black',
    label='Alta popularidade'
)

plt.title("Popularidade vs Valência das obras de Billie Eilish")
plt.xlabel('Valencia')
plt.ylabel('Popularidade')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)

plt.show()