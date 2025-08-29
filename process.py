import pytesseract
from pdf2image import convert_from_path
from PIL import Image
import os

def ocr_pdf_manuscrito(pdf_path, output_txt_file, language='spa'):
    """
    Realiza OCR en un archivo PDF con texto manuscrito y guarda el resultado en un archivo .txt.

    Args:
        pdf_path (str): La ruta al archivo PDF de entrada.
        output_txt_file (str): La ruta al archivo de texto donde se guardará el resultado.
        language (str): El código del idioma del texto en el PDF (por ejemplo, 'eng' para inglés, 'spa' para español).
    """
    try:
        # Paso 1: Convertir las páginas del PDF a una lista de imágenes
        print(f"Convirtiendo '{pdf_path}' a imágenes...")
        # Si instalaste Poppler en una ubicación personalizada en Windows, usa el argumento poppler_path
        # poppler_path = r"C:\ruta\a\tu\poppler\bin"
        # pages = convert_from_path(pdf_path, 300, poppler_path=poppler_path)
        poppler_path = r"poppler-25.07.0/Library/bin"
        pages = convert_from_path(pdf_path, 300, poppler_path=poppler_path) # 300 DPI es una buena resolución para OCR
        print(f"Se encontraron {len(pages)} páginas en el PDF.")

        # Abrir el archivo de salida en modo de escritura ('w') para guardar el texto extraído
        with open(output_txt_file, 'w', encoding='utf-8') as f:
            # Paso 2: Iterar sobre cada imagen (página) y aplicar OCR
            for i, page_image in enumerate(pages):
                print(f"Procesando página {i + 1}...")
                
                # Usar pytesseract para extraer el texto
                # Se pueden añadir configuraciones para mejorar la precisión con texto manuscrito
                custom_config = r'--oem 3 --psm 6'
                texto_extraido = pytesseract.image_to_string(page_image, lang=language, config=custom_config)
                
                # Escribir el texto extraído de la página en el archivo
                f.write(f"--- Página {i + 1} ---\n")
                f.write(texto_extraido)
                f.write("\n\n")

        print(f"¡Proceso completado! El texto ha sido guardado en '{output_txt_file}'")

    except Exception as e:
        print(f"Ha ocurrido un error: {e}")
        print("Asegúrate de haber instalado Tesseract y Poppler correctamente y que estén en el PATH de tu sistema.")

# --- INSTRUCCIONES DE USO ---
if __name__ == "__main__":
    # 1. Coloca el nombre de tu archivo PDF aquí
    archivo_pdf = "modelos_de_negocio.pdf" 
    
    # 2. Define el nombre del archivo de texto de salida
    archivo_salida = "texto_extraido.txt"
    
    # 3. Especifica el idioma de tus apuntes (código de 3 letras)
    #    'spa' para español, 'eng' para inglés.
    idioma = 'spa'
    
    # Verificar si el archivo PDF existe antes de procesarlo
    if os.path.exists(archivo_pdf):
        ocr_pdf_manuscrito(archivo_pdf, archivo_salida, language=idioma)
    else:
        print(f"Error: El archivo '{archivo_pdf}' no fue encontrado en el directorio.")
