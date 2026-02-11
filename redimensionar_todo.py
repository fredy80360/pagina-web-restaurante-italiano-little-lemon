from PIL import Image
import os

imagenes = [
    'img/ensalada.webp',
    'img/ensalada2.webp',
    'img/ensalada3.png',
    'img/pasta1.webp',
    'img/pasta2.webp',
    'img/pastas3.jpg',
    'img/pizza1.webp',
    'img/pizza2.webp',
    'img/pizza3.webp',
    'img/postres1.webp',
    'img/postres2.webp',
    'img/postres3.webp'
]

print('Dimensiones ACTUALES:')
for img_path in imagenes:
    if os.path.exists(img_path):
        img = Image.open(img_path)
        print(f'  {os.path.basename(img_path)}: {img.size}')

# Usar pizza2.webp como referencia
img_ref = Image.open('img/pizza2.webp')
dim = img_ref.size
print(f'\nRedimensionando todas a: {dim}\n')

for img_path in imagenes:
    if os.path.exists(img_path):
        img = Image.open(img_path)
        img_red = img.resize(dim, Image.Resampling.LANCZOS)
        img_red.save(img_path, 'WEBP', quality=90)
        print(f'OK: {os.path.basename(img_path)}')

print('\nListo! Todas las imagenes tienen las mismas dimensiones.')
