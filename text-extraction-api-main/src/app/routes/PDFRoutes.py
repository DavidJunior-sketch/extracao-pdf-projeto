from flask import Blueprint, request, jsonify
from app.controllers.PDFControllers import PDFController

pdf_bp = Blueprint ('pdf_routes', __name__)

@pdf_bp.route('/upload', methods=['POST'])
def upload_pdf():

    return PDFController.upload_pdf()
