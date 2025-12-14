import requests
from bs4 import BeautifulSoup
from datetime import datetime

print("Obteniendo noticias del Listín Diario...")

fecha = datetime.now().strftime('%d/%m/%Y %H:%M')
print(f"\nFecha de extracción: {fecha}")

url = "https://listindiario.com"
headers = {'User-Agent': 'Mozilla/5.0'}

respuesta = requests.get(url, headers=headers)
soup = BeautifulSoup(respuesta.text, 'html.parser')


enlaces = soup.find_all('a')

noticias = []
vistos = set()

for enlace in enlaces:
    titulo = enlace.text.strip()
    link = enlace.get('href', '')
    
    
    if len(titulo) > 30 and len(titulo) < 150 and titulo not in vistos:
        
        if link and not link.startswith('http'):
            link = url + link
        
        
        img = enlace.find('img')
        imagen = img.get('src', '') if img else ''
        
        
        if imagen and not imagen.startswith('http'):
            imagen = url + imagen
        
        noticias.append({
            'titulo': titulo,
            'link': link,
            'imagen': imagen
        })
        vistos.add(titulo)

print("\n=== NOTICIAS EXTRAÍDAS ===\n")
for i, noticia in enumerate(noticias[:20], 1):
    print(f"{i}. {noticia['titulo']}")
    print(f"   Link noticia: {noticia['link']}")
    print(f"   Link imagen: {noticia['imagen'] if noticia['imagen'] else 'Sin imagen'}")
    print()

print(f"Total: {len(noticias)} noticias extraídas")