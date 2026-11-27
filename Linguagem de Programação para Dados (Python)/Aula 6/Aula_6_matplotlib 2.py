import matplotlib.pyplot as plt
# 1. Dados simples do cotidiano
dias = ['Seg', 'Ter', 'Qua', 'Qui', 'Sex']
cafes_tomados = [2, 4, 3, 5, 1]
# 2. Criando o gráfico
plt.plot(dias, cafes_tomados, marker='o')
# 3. Nomeando cada pedaço que você explicou
plt.title('Consumo de Café ao Longo da Semana', fontsize=20)  # Manchete
plt.xlabel('Dias da Semana')                    # Eixo Horizontal (X)
plt.ylabel('Quantidade de Xícaras')              # Eixo Vertical (Y)
plt.tick_params(axis="x", rotation=45)
plt.yticks(range(0, max(cafes_tomados) + 1))  # ticks inteiros no eixo Y
# 4. Exibindo na tela
plt.show()

