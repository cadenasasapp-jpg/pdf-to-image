from flask import Flask, request, send_file
import fitz  # PyMuPDF
import io
import os

app = Flask(__name__)

@app.route('/convert', methods=['POST'])
def convert_pdf():
    # 1. Verificar que se envió un archivo
    if 'file' not in request.files:
        return {"error": "No se envió ningún archivo"}, 400
    
    file = request.files['file']
    
    try:
        # 2. Leer los bytes del PDF
        pdf_bytes = file.read()
        
        # 3. Abrir el PDF con PyMuPDF
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        
        # 4. Seleccionar la primera página (índice 0)
        page = doc.load_page(0)
        
        # 5. Renderizar a imagen (Matrix 2.0 mejora la nitidez)
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
        
        # 6. Guardar en un buffer de memoria como PNG
        img_io = io.BytesIO(pix.tobytes("png"))
        img_io.seek(0)
        
        return send_file(img_io, mimetype='image/png')
    
    except Exception as e:
        return {"error": str(e)}, 500

if __name__ == '__main__':
    # Usar el puerto que asigne Render o el 5000 por defecto
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
