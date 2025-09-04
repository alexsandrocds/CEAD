#!/usr/bin/env python3
import os
import sys

# Adicionar o diretório do projeto ao path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# Configurar Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = 'asdf#FGSgvasgf$5$WGT'
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(project_root, 'src', 'database', 'app.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar SQLAlchemy
db = SQLAlchemy(app)

# Definir modelos diretamente aqui para evitar problemas de importação
from datetime import datetime

class Usuario(db.Model):
    __tablename__ = 'usuarios'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __init__(self, username, password_hash):
        self.username = username
        self.password_hash = password_hash
    
    @staticmethod
    def create_default_user():
        from werkzeug.security import generate_password_hash
        
        # Verificar se usuário já existe
        existing_user = Usuario.query.filter_by(username='admin').first()
        if existing_user:
            print("Usuário admin já existe")
            return existing_user
        
        # Criar usuário padrão
        password_hash = generate_password_hash('admin123')
        user = Usuario(username='admin', password_hash=password_hash)
        
        db.session.add(user)
        db.session.commit()
        
        print("Usuário admin criado com sucesso")
        return user

class Relatorio(db.Model):
    __tablename__ = 'relatorios'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # Informações básicas
    congregacao = db.Column(db.String(200), nullable=False)
    area = db.Column(db.String(100), nullable=False)
    mes = db.Column(db.String(20), nullable=False)
    ano = db.Column(db.Integer, nullable=False)
    data_criacao = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Matriculados na CEAD
    matriculados_total = db.Column(db.Integer, default=0)
    dirigente = db.Column(db.Integer, default=0)
    vice_dirigente = db.Column(db.Integer, default=0)
    secretaria = db.Column(db.Integer, default=0)
    vice_secretaria = db.Column(db.Integer, default=0)
    adultos = db.Column(db.Integer, default=0)
    jovens = db.Column(db.Integer, default=0)
    adolescentes = db.Column(db.Integer, default=0)
    criancas = db.Column(db.Integer, default=0)
    
    # Atividades realizadas
    evang_pessoal = db.Column(db.Integer, default=0)
    evang_transito = db.Column(db.Integer, default=0)
    evang_infantil = db.Column(db.Integer, default=0)
    evang_noturno = db.Column(db.Integer, default=0)
    evang_lar = db.Column(db.Integer, default=0)
    culto_relampago = db.Column(db.Integer, default=0)
    culto_mensal = db.Column(db.Integer, default=0)
    culto_missoes = db.Column(db.Integer, default=0)
    culto_missoes_domingo = db.Column(db.String(10), default='')
    ponto_pregacao = db.Column(db.Integer, default=0)
    culto_rodizio = db.Column(db.Integer, default=0)
    consagracao = db.Column(db.Integer, default=0)
    concentracao_evangelica = db.Column(db.Integer, default=0)
    visita_novos_convertidos = db.Column(db.Integer, default=0)
    visita_enfermos = db.Column(db.Integer, default=0)
    visita_nao_convertidos = db.Column(db.Integer, default=0)
    
    # Frequência nas orações da Mocidade
    oracao_dirigente = db.Column(db.Integer, default=0)
    oracao_vice_dirigente = db.Column(db.Integer, default=0)
    oracao_secretaria = db.Column(db.Integer, default=0)
    oracao_vice_secretaria = db.Column(db.Integer, default=0)
    oracao_adultos = db.Column(db.Integer, default=0)
    oracao_jovens = db.Column(db.Integer, default=0)
    oracao_adolescentes = db.Column(db.Integer, default=0)
    oracao_criancas = db.Column(db.Integer, default=0)
    
    # Conversões
    conversoes_total = db.Column(db.Integer, default=0)
    
    # Bençãos agradecidas
    batismos = db.Column(db.Integer, default=0)
    renovos = db.Column(db.Integer, default=0)
    curas_divinas = db.Column(db.Integer, default=0)
    
    # Literatura distribuída
    literatura_distribuida = db.Column(db.Integer, default=0)
    
    # Atividades a nível de área
    conferencia_missionaria = db.Column(db.Integer, default=0)
    pre_congresso = db.Column(db.Integer, default=0)
    formatura_discipulado = db.Column(db.Integer, default=0)
    culto_jovens_unificado = db.Column(db.Integer, default=0)
    culto_jovens_sabado = db.Column(db.String(10), default='')
    culto_jovens_mensal = db.Column(db.Boolean, default=False)
    cruzada_evangelistica = db.Column(db.Integer, default=0)
    
    # Discipulado - Turmas Ativas por Ciclo
    turmas_basico = db.Column(db.Integer, default=0)
    turmas_intermediario = db.Column(db.Integer, default=0)
    turmas_avancado = db.Column(db.Integer, default=0)
    turmas_total = db.Column(db.Integer, default=0)
    
    # Discipulado - Professores e Responsável
    total_professores = db.Column(db.Integer, default=0)
    possui_responsavel_discipulado = db.Column(db.Boolean, default=False)
    
    # Discipulado - Alunos Matriculados por Ciclo
    alunos_basico = db.Column(db.Integer, default=0)
    alunos_intermediario = db.Column(db.Integer, default=0)
    alunos_avancado = db.Column(db.Integer, default=0)
    alunos_total = db.Column(db.Integer, default=0)
    
    # Discipulado - Alunos por Faixa
    disc_adolescentes = db.Column(db.Integer, default=0)
    disc_jovens = db.Column(db.Integer, default=0)
    disc_adultos = db.Column(db.Integer, default=0)
    disc_idosos = db.Column(db.Integer, default=0)
    disc_pcd = db.Column(db.Integer, default=0)
    
    # Discipulado - Presenças e Ausências
    total_presencas = db.Column(db.Integer, default=0)
    total_ausencias = db.Column(db.Integer, default=0)
    
    # Discipulado - Outros dados
    novos_alunos_mes = db.Column(db.Integer, default=0)
    concluintes_aguardando_batismo = db.Column(db.Integer, default=0)
    visitas_novos_convertidos_disc = db.Column(db.Integer, default=0)
    aconselhamento_individual = db.Column(db.Integer, default=0)
    visitas_ministeriais_discipulado = db.Column(db.Integer, default=0)
    visitas_apoios_area = db.Column(db.Integer, default=0)
    dias_discipulado_cultos = db.Column(db.Integer, default=0)
    
    # Assinaturas digitais
    assinatura_responsavel_congregacao = db.Column(db.Text, default='')
    assinatura_dirigente_coordenador = db.Column(db.Text, default='')
    assinatura_supervisao_campanhas = db.Column(db.Text, default='')

class RelatorioWorkflow(db.Model):
    __tablename__ = 'relatorio_workflow'
    
    id = db.Column(db.Integer, primary_key=True)
    relatorio_id = db.Column(db.Integer, db.ForeignKey('relatorios.id'), nullable=False)
    status = db.Column(db.String(50), nullable=False, default='rascunho')
    
    # Etapas de assinatura
    responsavel_assinado = db.Column(db.Boolean, default=False)
    responsavel_data = db.Column(db.DateTime)
    responsavel_observacoes = db.Column(db.Text)
    
    dirigente_assinado = db.Column(db.Boolean, default=False)
    dirigente_data = db.Column(db.DateTime)
    dirigente_observacoes = db.Column(db.Text)
    
    supervisao_assinado = db.Column(db.Boolean, default=False)
    supervisao_data = db.Column(db.DateTime)
    supervisao_observacoes = db.Column(db.Text)
    
    # Metadados
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)
    atualizado_em = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# Executar inicialização
if __name__ == '__main__':
    with app.app_context():
        # Remover banco existente se houver
        db_path = os.path.join(project_root, 'src', 'database', 'app.db')
        if os.path.exists(db_path):
            os.remove(db_path)
            print("Banco de dados anterior removido")
        
        # Criar todas as tabelas
        db.create_all()
        print("Tabelas criadas com sucesso:")
        
        # Verificar tabelas criadas
        from sqlalchemy import inspect
        inspector = inspect(db.engine)
        for table_name in inspector.get_table_names():
            print(f"  - {table_name}")
            columns = inspector.get_columns(table_name)
            for col in columns:
                print(f"    {col['name']} ({col['type']})")
        
        # Criar usuário padrão
        Usuario.create_default_user()
        
        print("\nBanco de dados inicializado com sucesso!")
        print("Credenciais: admin/admin123")

