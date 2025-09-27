# Тестовое задание DevOps

## 📦 Состав архива
- `ansible/`
  - `deploy.yml` — плейбук для развёртывания Python-сервиса
  - `deploy_docker.yml` — плейбук для сборки и запуска Docker-контейнера
  - `hosts.ini` — список хостов для Ansible
- `src/`
  - `metrics_server.py` — код микросервиса
  - `Dockerfile` — Docker-образ для микросервиса
  - `requirements.txt` — зависимости Python
- `README.md` — этот файл с инструкциями

---

## 🚀 Варианты развёртывания

### 1. Локально (Python)
1. Установить зависимости:
   ```bash
   pip3 install -r src/requirements.txt
2. Запустить сервис:
	python3 src/metrics_server.py
3.Проверить работу:
	curl http://127.0.0.1:8080/metrics
