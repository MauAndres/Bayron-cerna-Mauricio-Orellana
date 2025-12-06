import os
import urllib.request
from pathlib import Path

# Define las imágenes a descargar
IMAGES = {
    'bmw_m4.jpg': 'https://mundotuerca.cl/wp-content/uploads/2023/06/precio-bmw-m4-2022-descubre-cuanto-cuesta-6.jpg',
    'mercedes_amg.jpg': 'https://d2ivfcfbdvj3sm.cloudfront.net/7fc965ab77efe6e0fa62e4ca1ea7673bb25945510a1e3d8e88cb/stills_0640_png/MY2019/13401/13401_st0640_159.png',
    'porsche_911.jpg': 'https://cdn.motor1.com/images/mgl/ElN7N/s1/2020-porsche-911-carrera-s.jpg',
    'audi_r8.jpg': 'https://cimg0.ibsrv.net/cimg/www.audiworld.com/1600x900_85-1/444/2019-audi-r8-v10-performance-quattro-vegas-yellow-404444.jpg',
    'tesla_model_s.jpg': 'https://i.pinimg.com/originals/37/06/dd/3706dda3a14caac02c2513521d3a8bda.jpg',
    'ferrari_488.jpg': 'https://www.leasevehicles.co.uk/blog/wp-content/uploads/2022/10/Ferrari-488.jpg',
    'lamborghini_huracan.jpg': 'https://images.unsplash.com/photo-1568605114967-8130f3a36994?auto=format&fit=crop&w=800&q=80',
    'chevrolet_camaro.jpg': 'https://i.ytimg.com/vi/iu8uUAZ_AsY/maxresdefault.jpg',
    'jaguar_ftype.jpg': 'https://images.unsplash.com/photo-1618405732800-b876ed11b716?auto=format&fit=crop&w=800&q=80',
    'maserati_mc20.jpg': 'https://images.unsplash.com/photo-1503376780353-7e6692767b70?auto=format&fit=crop&w=800&q=80',
}

# Ruta donde se guardarán las imágenes
BASE_DIR = Path(__file__).resolve().parent.parent
MEDIA_DIR = BASE_DIR / 'media' / 'vehicles'

# Crear la carpeta si no existe
MEDIA_DIR.mkdir(parents=True, exist_ok=True)

print("📥 Descargando imágenes...")

for filename, url in IMAGES.items():
    filepath = MEDIA_DIR / filename
    
    # Si la imagen ya existe, saltar
    if filepath.exists():
        print(f"✓ {filename} ya existe")
        continue
    
    try:
        print(f"⏳ Descargando {filename}...")
        urllib.request.urlretrieve(url, filepath)
        print(f"✓ {filename} descargado correctamente")
    except Exception as e:
        print(f"✗ Error descargando {filename}: {e}")

print("\n✅ Descarga completada")