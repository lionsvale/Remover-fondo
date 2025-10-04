from rembg import remove
from PIL import Image
import os

def remover_fondo_imagen(ruta_entrada: str, ruta_salida: str):
    try:
        input_image = Image.open(ruta_entrada)

        output_image = remove(input_image, alpha_matting=True)
        
        output_image.save(ruta_salida)
        
        print(f"✅ Fondo removido con éxito. Imagen guardada en: {os.path.abspath(ruta_salida)}")
        
    except FileNotFoundError:
        print(f"❌ Error: El archivo de entrada no se encontró en '{ruta_entrada}'")
    except Exception as e:
        print(f"❌ Ocurrió un error al procesar la imagen: {e}")

if __name__ == "__main__":
    nombre_imagen_entrada = "captura.png" 
    nombre_imagen_salida = "output_image_sin_fondo.png" 
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    ruta_entrada = os.path.join(script_dir, nombre_imagen_entrada)
    ruta_salida = os.path.join(script_dir, nombre_imagen_salida)

    print(f"Intentando remover fondo de: {nombre_imagen_entrada}")
    
    remover_fondo_imagen(ruta_entrada, ruta_salida)