import os
import sys

# Adicionar o diretório pai ao path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# Criar app Flask
app = Flask(__name__)
app.config['SECRET_KEY'] = 'asdf#FGSgvasgf$5$WGT'
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(os.path.dirname(__file__), 'src', 'database', 'app.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar SQLAlchemy
db = SQLAlchemy(app)

# Importar modelos na ordem correta
with app.app_context():
    # Primeiro importar o modelo base
    from src.models.relatorio import Relatorio
    from src.models.usuario import Usuario
    
    # Depois importar o modelo que depende do primeiro
    from src.models.workflow import RelatorioWorkflow
    
    # Criar todas as tabelas
    db.create_all()
    
    # Criar usuário padrão
    Usuario.create_default_user()
    
    print("Banco de dados inicializado com sucesso!")
    print("Tabelas criadas:")
    print("- relatorios")
    print("- usuarios") 
    print("- relatorio_workflow")
    print("Usuário padrão criado: admin/admin123")

