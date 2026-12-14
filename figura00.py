import matplotlib.pyplot as plt
import networkx as nx
import os

# Crear directorio de imágenes
os.makedirs("img", exist_ok=True)

# ==============================
# 1️⃣ Flujo de dinero - Sistema Actual
# ==============================
G_actual = nx.DiGraph()
nodos = ['Ciudadanos', 'Empresas', 'Estado', 'Bancos', 'BCE']
G_actual.add_nodes_from(nodos)

edges_actual = [
    ('Ciudadanos', 'Estado'),   # impuestos
    ('Empresas', 'Estado'),     # impuestos
    ('Bancos', 'Estado'),       # compra de deuda pública
    ('Bancos', 'Ciudadanos'),   # créditos
    ('Bancos', 'Empresas'),     # créditos
    ('Bancos', 'BCE'),          # fondos del BCE
]

pos_actual = {
    'Ciudadanos': (0, 0),
    'Empresas': (2, 0),
    'Estado': (1, 2),
    'Bancos': (3, 2),
    'BCE': (3, 4)
}

plt.figure(figsize=(10, 7))
nx.draw_networkx_nodes(G_actual, pos_actual, node_color='lightgrey', node_size=2000)
nx.draw_networkx_edges(G_actual, pos_actual, edgelist=edges_actual, edge_color='red', arrows=True, width=2)
nx.draw_networkx_labels(G_actual, pos_actual, font_size=12)
plt.title("Sistema Actual: Flujo de Dinero")
plt.tight_layout()
plt.savefig("img/flujo_dinero_actual.png", dpi=300)
plt.close()


# ==============================
# 2️⃣ Flujo de dinero - Sistema Propuesto
# ==============================
G_propuesto = nx.DiGraph()
G_propuesto.add_nodes_from(nodos)

edges_propuesto = [
    ('BCE', 'Estado'),
    ('BCE', 'Empresas'),
    ('BCE', 'Ciudadanos')
]

# Reajustamos posiciones para mejor visualización
pos_propuesto = {
    'Ciudadanos': (1, 0),
    'Empresas': (-1, 0),
    'Estado': (0, 2),
    'Bancos': (1.5, 2),  # movido un poco a la izquierda
    'BCE': (0, 4)
}

plt.figure(figsize=(16, 7))
nx.draw_networkx_nodes(G_propuesto, pos_propuesto, node_color='lightgrey', node_size=2000)
nx.draw_networkx_edges(G_propuesto, pos_propuesto, edgelist=edges_propuesto, edge_color='blue', arrows=True, width=2, style='dashed')
nx.draw_networkx_labels(G_propuesto, pos_propuesto, font_size=12)

# Anotación sobre la banca (dentro de la figura pero fuera del nodo)
plt.text(1.8, 2, "BANCOS:\nSolo hacen de intermediación\nSin cargo a clientes\nCoste financiado y negociado con el BC\n\nDado que es el BCE quien crea el dinero,\nlos bancos no tienen que tener bebeficios \npor su creacción",
         fontsize=10, color='gray', ha='left', va='center', weight='bold')

plt.title("Sistema Propuesto: Flujo de Dinero")
plt.tight_layout()
plt.savefig("img/flujo_dinero_propuesto.png", dpi=300)
plt.close()


# ==============================
# 3️⃣ Deuda vs Interés/Subvención
# ==============================
personas = ['Muy pobre', 'Pobre', 'Media', 'Rica', 'Muy rica']
capital_solicitado = [100000]*5
interes = [0, 0, 0, 20000, 40000]
subvencion = [30000, 20000, 0, 0, 0]

plt.figure(figsize=(10,6))
plt.bar(personas, capital_solicitado, color='green', label='Capital solicitado')

# Intereses
plt.bar(personas, interes, bottom=capital_solicitado, color='orange', label='Interés a pagar')

# Subvención sobre el capital solicitado (parte hacia abajo)
for i, subv in enumerate(subvencion):
    if subv > 0:
        plt.bar(personas[i], subv, bottom=capital_solicitado[i]-subv, color='lightgreen',
                label='----Subvencionado por el BCE' if i==0 else "")
       
plt.ylabel("Euros")
plt.title("Deuda vs Interés/Subvención según patrimonio")
plt.legend()
plt.tight_layout()
plt.savefig("img/deuda_vs_subvencion.png", dpi=300)
plt.close()


# ==============================
# 4️⃣ Distribución de dinero por países (tarta)
# ==============================
paises = ['Alemania', 'Francia', 'Italia', 'España', 'Portugal', 'Polonia']
distribucion = [2200, 1800, 1500, 1200, 250, 600]  # en miles de millones € aprox.

plt.figure(figsize=(8,8))
plt.pie(distribucion, labels=paises, autopct='%1.1f%%', startangle=140)
plt.title("Distribución de recursos por países (2025)")
plt.tight_layout()
plt.savefig("img/distribucion_paises.png", dpi=300)
plt.close()

print("✅ Todas las gráficas generadas en ./img/")
