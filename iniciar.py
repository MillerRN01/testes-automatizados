import os
import sys
import subprocess
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VENV = ROOT / ".venv"
PYTHON = VENV / "Scripts" / "python.exe"
FRONTEND = ROOT / "docs" / "index.html"


def ensure_venv():
    if not PYTHON.exists():
        print("Criando ambiente virtual...")
        subprocess.run([sys.executable, "-m", "venv", str(VENV)], check=True)
        print("Instalando dependencias (pode levar alguns minutos)...")
        subprocess.run([str(PYTHON), "-m", "pip", "install", "-r", str(ROOT / "requirements.txt")], check=True)
    else:
        print("Ambiente virtual ja existe, pulando instalacao.")


def main():
    ensure_venv()
    print("Executando testes...")
    subprocess.run([str(PYTHON), "-m", "pytest", "-q"], cwd=str(ROOT))
    webbrowser.open(FRONTEND.as_uri())
    print("Concluido.")


if __name__ == "__main__":
    main()

