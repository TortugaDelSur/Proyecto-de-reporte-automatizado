import pandas as pd
import matplotlib.pyplot as plt
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

total = 0
suma_propinas = []
avg = 0

informe = pd.read_csv("/Portafolio/dataSets/tips.csv")
df = pd.DataFrame(informe)

#Create the data to create the bars graphic
valor_x = set(informe['size'])

for i in valor_x:
    for index, row in df.iterrows():
        if row['size'] == i:
            total = total + row['tip']
    suma_propinas.append(total)
    total = 0

fig, ax = plt.subplots()
size = str(valor_x).split()
counts = suma_propinas

ax.bar(size,counts)
ax.set_ylabel("cantidad de propina")
ax.set_xlabel("cantidad de personas")
ax.set_title('Cantidad de propina en relacion a la cantidad de personas')

plt.savefig("Cantidad_propina.png")
plt.close()
#Create the second graphic
suma_propinas = []
total = 0
gender = ['Male','Female']
for q in gender:
    for index,rows in df.iterrows():

        if rows['sex'] == q:
            avg += 1
            total = total + rows['tip']
    suma_propinas.append(total/avg)

fig, ax = plt.subplots()

labels = gender
sizes = suma_propinas
ax.set_title('Cantidad de propina en relacion a genero')
ax.pie(sizes,labels=labels,autopct="%1.1f%%")

plt.savefig("Propina_hombres_mujeres.png")

#Report Creation
w, h = A4
c = canvas.Canvas("Reporte Semanal de propinas.pdf",pagesize=A4)
c.drawString(120,800,"Reporte de propinas por la cantidad de personas en una mesa")
x=50
y=h-50
c.line(x,y,x+500,y)
c.drawImage("Cantidad_propina.png",150,h-400,width=300,height=300)
c.drawString(170,400,"Porcentaje de propinas basado en el genero")
c.line(50,390,x+500,390)
c.drawImage("Propina_hombres_mujeres.png",100,h-850,width=400,height=350)
c.drawString(10,10,"Hecho por Tortugamarina")
c.save()