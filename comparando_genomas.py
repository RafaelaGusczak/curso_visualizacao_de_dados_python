entrada = open("bacteria.fasta").read()
saida = open("bacteria.html", "w")

cont = {}

for i in ['A', 'T', 'C', 'G']:
    for j in ['A', 'T', 'C', 'G']:
        cont[i + j] = 0

entrada = entrada.replace("\n", "")

for k in range(len(entrada)-1):
    par = entrada[k] + entrada[k+1]
    if par in cont:
        cont[par] += 1

# HTML
saida.write("<div>")

i = 1
for k in cont:
    transparencia = cont[k] / max(cont.values())
    saida.write(f"<div title='{k}: {cont[k]}' style='width:100px; border:1px solid #111; color: #fff; height:100px; float:left; background-color:rgba(0, 0, 0, {transparencia})'>{k}</div>")
    
    if i % 4 == 0:
        saida.write("<div style='clear:both'></div>")
    i += 1  # corrigido: fora do if

saida.write("</div>")  # fecha a div principal
saida.close()
