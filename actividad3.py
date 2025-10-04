from rembg import remove
from PIL import Image
import os
input_path = os.path.join("input", "entrada.png")
output_path = os.path.join("output", "salida.png")

with Image.open(input_path) as img:

    result = remove(img)
    result.save(output_path)

print(f"Proceso completado. Imagen guardada en: {output_path}")
