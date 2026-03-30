from flask import request, jsonify
from app.extensions import db
from app.models.PDFModels import PDFModel
from pypdf import PdfReader


class PDFController:
    @staticmethod
    def upload_pdf():
        file = request.files.get('file')
        if not file:
            return jsonify({"error": "Nenhum arquivo enviado"}), 400

        reader = PdfReader(file.stream)
        texto_completo = ""
        for page in reader.pages:
            texto_extraido = page.extract_text()
            if texto_extraido:
                texto_completo += texto_extraido

        nova_extracao = PDFModel(
            name=file.filename,
            text=texto_completo
        )

        db.session.add(nova_extracao)
        db.session.commit()


        return jsonify({
            "mensagem": "Salvo com sucesso!",
            "id": nova_extracao.id,
            "texto": texto_completo
        }), 201