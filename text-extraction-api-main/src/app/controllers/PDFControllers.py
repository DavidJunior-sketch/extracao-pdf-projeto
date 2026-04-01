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

        return jsonify({"message": "Extração criada com sucesso"}), 201

    @staticmethod
    def get_by_id(id):
        extraction = PDFModel.query.get(id)
        if not extraction:
            return jsonify({"error": "Documento não encontrado"}), 404


        return jsonify({
            "id": extraction.id,
            "texto": extraction.name,
            "text": extraction.text
        }), 200

    @staticmethod
    def list_all():
        page = request.args.get('page',1,type=int)
        limit = request.args.get('limit',10,type=int)
        name_filter = request.args.get('name', None)

        query = PDFModel.query

        if name_filter:
           query = query.filter(PDFModel.name.ilike(f"%{name_filter}%"))

        pagination = query.paginate(page=page, per_page=limit, error_out=False)

        extractions = []
        for item in pagination.items:
            extractions.append({
                "id":item.id,
                "name": item.name,
                "text":item.text
            })

        return jsonify({
       "total": pagination.total,
       "pages": pagination.pages,
       "current_page": pagination.page,
       "data": extractions
    }), 200