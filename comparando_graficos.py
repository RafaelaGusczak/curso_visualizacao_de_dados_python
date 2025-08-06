import matplotlib.pyplot as plt

x1 = [1, 3, 5, 7, 0]
y1 = [2, 3, 7, 1, 0]

x2 = [2, 4, 6, 8, 10]
y2 = [5, 1, 3, 7, 4]


title = "Comparando Gráficos de Barras"
eixoX = "Eixo X"
eixoY = "Eixo Y"

# Legendas
plt.title(title)
plt.xlabel(eixoX)
plt.ylabel(eixoY)

plt.bar(x1, y1, label = "Grupo 1")
plt.bar(x2, y2, label = "Grupo 2")
plt.legend()
plt.show()