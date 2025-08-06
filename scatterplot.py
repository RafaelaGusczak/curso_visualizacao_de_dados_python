import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 3, 7, 1, 0]

title = "Scatterplot: Gráfico de Dispersão"
eixoX = "Eixo X"
eixoY = "Eixo Y"

# Legendas
plt.title(title)
plt.xlabel(eixoX)
plt.ylabel(eixoY)

plt.scatter(x, y, label = "Meus pontos", color = "r")
plt.plot(x, y)
plt.legend()

plt.show()