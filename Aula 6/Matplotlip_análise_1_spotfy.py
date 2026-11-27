# Importando bibliotecas
import pandas as pd
import matplotlib.pyplot as plt

# Realizando a leitura do arquivo
df = pd.read_csv('https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-01-21/spotify_songs.csv')

# Fazendo uma cópia dos dados
data = df.copy()

print(data.info())

#Desafio 1: Desafio 1 — Popularidade e características musicais
#Nível intermediário
#Gráfico de dispersão (Scatter Plot)

#Problema:

#Você foi contratado para investigar se existe alguma relação entre a popularidade das músicas e suas características emocionais.

#Uma equipe de marketing quer descobrir se músicas consideradas mais positivas emocionalmente também apresentam maior popularidade no Spotify.

#Sua missão:
#1. Selecione as 50 músicas mais populares do dataset.
#2. Utilize track_popularity e valence para investigar a relação entre as duas variáveis.
#3. Crie um gráfico de dispersão utilizando Matplotlib.
#4. Adicione:
   #- Título do gráfico.
   #- Nome dos eixos X e Y.
   #- Legenda, se necessária.
   #- Transparência nos pontos (alpha).
#Perguntas que você precisa responder:
#- Existe uma tendência de músicas mais alegres serem mais populares? Não exatamente. No gráfico as variáveis de apresentaram extretamente dispersas.
#- Os pontos estão concentrados em alguma região? Não, eles estão extremamente dispersos.
#- Existem músicas muito populares com baixa valência? Existem! Na realidade, muitas músicas extremamente populares, se apresentaram com uma valência abaixo de 0.6

#Iniciando seleção Análise 1:
selecao_colunas = ['track_name', 'track_id', 'track_artist', 'track_popularity', 'valence']

base_dados = df[selecao_colunas]

base_dados = base_dados.drop_duplicates(subset='track_id')

base_dados_sorted = base_dados.sort_values(by='track_popularity', ascending=False)
top_50 = base_dados_sorted.head(100)

print(top_50)

#Configurando elemento x e elementos y:
x = base_dados_sorted['valence'].head(50)
y = base_dados_sorted['track_popularity'].head(50)

#Criando o gráfico
plt.scatter(x, y)

#adiciona títulos e rótulos
plt.title('Positividade e Popularidade, andam juntas?')
plt.xlabel('Valencia')
plt.ylabel('Popularidade')

#Exibição do Gráfico
plt.show()
