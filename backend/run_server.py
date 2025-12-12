#!/usr/bin/env python3
"""
Script para executar o servidor FastAPI.
Configura o path corretamente antes de iniciar o servidor.
Carrega variáveis de ambiente do arquivo .env.
"""
import sys
from pathlib import Path

# Adiciona o diretório raiz ao path
root_dir = Path(__file__).parent.parent
sys.path.insert(0, str(root_dir))
sys.path.insert(0, str(root_dir / "backend"))

# Carregar variáveis de ambiente do .env
try:
    from dotenv import load_dotenv
    env_path = root_dir / ".env"
    if env_path.exists():
        load_dotenv(env_path)
        print(f"✓ Variáveis de ambiente carregadas de {env_path}")
    else:
        print(f"⚠ Arquivo .env não encontrado em {env_path}")
except ImportError:
    print("⚠ python-dotenv não instalado. Variáveis de ambiente devem ser configuradas manualmente.")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

