from app.extensions import db

class PDFModel(db.Model):
    __tablename__ ='pdfs'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    text = db.Column(db.Text, nullable=False)

    def __init__(self, name: str, text: str):
        self.name = name
        self.text = text