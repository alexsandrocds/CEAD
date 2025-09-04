from src.main import app
from src.models.relatorio import db, Relatorio
from src.models.usuario import Usuario
from src.models.workflow import RelatorioWorkflow

with app.app_context():
    db.create_all()
    Usuario.create_default_user()
    print("Banco de dados inicializado e tabelas criadas.")

