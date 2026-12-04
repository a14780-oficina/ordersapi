# Bibliotecas da aplicação 
pip install fastapi uvicorn sqlalchemy passlib[cript] python-jose[crypography]  python-dotenv python-multipart 

# Executar a aplicação
uvicorn main:app --reload

# Modulo para migrar classes para a base de dados
pip install alembic
alembic init alembic

# Configuraçoes alembic
no ficheiro alembic.ini, alterar o caminho da base de dados(sqlalchemy.url)
no ficheiro env.py, importar a variavel Base
import sys
import os 
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),".."))) 

Ainda no ficheiro env.py, antes da linha target_metadata: 
from models import Base
target_metadata = Base.metadata

# Criar o ficheiro de migração 
alembic revision --autogenerate -m "nome_migracao"


# Executar a migração 
alembic upgrade head

# dependencias 
# e uma funcao que vai ser passada como parametro para outra funcao 

# Se der erro ao testar a pass encriptada. Executar no terminal : 
py -m pip uninstall passlib bcrypt
py -- pip install passlib== 1.7.4 bcrypt==4.0.1