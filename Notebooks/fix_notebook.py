import json

with open('02_Modelo_sistema_de_recomendaciones.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

if 'widgets' in nb.get('metadata', {}):
    del nb['metadata']['widgets']

with open('02_Modelo_sistema_de_recomendaciones.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)

print('Listo, metadata de widgets eliminada')
