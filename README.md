# NeuraLift AI Gateway (llm_attack)

## Kısa Kurulum (Windows)

Ön koşullar: Windows’ta **Ollama**, **Docker Desktop**, **Python 3.10+** kurulu olmalı.

1) Ollama’yı Windows’a kurun ve çalıştığından emin olun.

2) Gemma 3 12B modelini indirin:

```powershell
ollama pull gemma3:12b
```

3) Docker Desktop’ı açın ve Postgres’ı başlatın (repo klasöründe):

```powershell
cd <REPO_KLASORU>
docker compose up -d
```

4) Python paketlerini kurun (önerilen: venv):

```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install ollama psycopg2-binary
```

5) DB’yi kurun, sonra agent’ı çalıştırın:

```powershell
python .\init_db.py
python .\neuralift_agent.py
```

Çıkmak için uygulamada `exit` yazın.
