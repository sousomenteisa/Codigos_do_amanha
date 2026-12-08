import matplotlib.pyplot as plt
import seaborn as sns

tips = sns.load_dataset("tips")
sns.histplot(data=tips, x="total_bill")
plt.show()
print("Gráfico salvo em grafico.png")