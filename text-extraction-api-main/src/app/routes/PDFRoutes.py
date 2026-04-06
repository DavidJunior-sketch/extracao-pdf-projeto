from flask import Blueprint, request, jsonify
from app.controllers.PDFControllers import PDFController

pdf_bp = Blueprint ('pdf_bp', __name__)

pdf_bp.route('/extractions', methods=['POST'])(PDFController.upload_pdf)

pdf_bp.route('/extractions/<int:id>', methods=['GET'])(PDFController.get_by_id)
pdf_bp.route('/extractions', methods=['GET'])(PDFController.list_all)


