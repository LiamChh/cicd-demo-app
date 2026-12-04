
# 🚀 CI/CD Demo App (Python)

![CI](https://github.com/ThisIsMikeyS/cicd-demo-app/actions/workflows/python-app.yml/badge.svg)
![Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen.svg)
![Lint](https://img.shields.io/badge/lint-passing-brightgreen.svg)
![Last Commit](https://img.shields.io/github/last-commit/ThisIsMikeyS/cicd-demo-app)
[![codecov](https://codecov.io/gh/ThisIsMikeyS/cicd-demo-app/branch/main/graph/badge.svg)](https://codecov.io/gh/ThisIsMikeyS/cicd-demo-app)


A minimal Python project to demonstrate continuous integration (CI) and code quality enforcement using GitHub Actions, `unittest`, `coverage.py`, and `flake8`.

---

## ✨ Features

- ✅ Basic Python calculator module (`add`, `subtract`, `multiply`, `divide`)
- 🧪 Unit-tested with `unittest`
- 📊 Coverage reporting via `coverage.py`
- 🧼 Linting enforced using `flake8` for code quality
- 🔁 CI pipeline with GitHub Actions
- 🛠 Compatible with Visual Studio 2022 on Windows 11

---

## 📁 Project Structure

```
CICDDemoApp/
├── src/
│   └── calculator.py            # Application logic
├── tests/
│   └── test_calculator.py       # Unit tests
├── .github/
│   └── workflows/
│       └── python-app.yml       # CI/CD pipeline config
├── .coveragerc                  # Coverage config
├── .flake8                      # Flake8 linting config
├── requirements.txt             # Project dependencies
├── README.md                    # Project documentation
├── LICENSE                      # MIT License
```

---

## 🧪 Running the Tests Locally

```bash
# Run unit tests
python -m unittest discover -s tests

# Run tests with coverage
coverage run -m unittest discover -s tests
coverage report
```

---

## 🧼 Lint Check (flake8)

```bash
flake8 src tests
```

---

## ⚙️ CI/CD Pipeline (GitHub Actions)

This repo includes a GitHub Actions workflow that:

- Runs on `push` and `pull_request` to `main`
- Installs Python 3.10
- Installs dependencies from `requirements.txt`
- Runs `flake8` for code linting
- Runs `unittest` with coverage tracking
- Fails the build if linting or tests fail

Workflow location:

```
.github/workflows/python-app.yml
```

---

## 🚀 Getting Started (Development)

### Prerequisites

- Python 3.10+
- GitHub account
- (Optional) Visual Studio 2022 with Python development tools

### Clone and Run

```bash
git clone https://github.com/ThisIsMikeyS/cicd-demo-app.git
cd cicd-demo-app
python src/calculator.py
```

---

## 🧑‍💻 Author

**Michael Saunders**  
Freelance Software & Systems Developer | Technical Writer  
[LinkedIn](https://www.linkedin.com/in/michael-saunders-805785128/) · [GitHub](https://github.com/ThisIsMikeyS)

---

## 📚 License

This project is licensed under the MIT License – see the `LICENSE` file for details.

## Практическая работа № 2. CI/CD

Локальный CI/CD Pipeline с использованием Jenkins,
Docker и Ansible.

### Установка зависимостей

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Проверка кода

```bash
flake8 src tests
```

### Запуск тестов и Coverage

```bash
python3 -m unittest discover -s tests -v
coverage run -m unittest discover -s tests
coverage report -m
coverage xml -o coverage.xml
```

### Сборка Docker-образа

```bash
docker build -t student-app:local .
```

### Ручной запуск контейнера

```bash
docker run -d --name student-app-local \
  -p 127.0.0.1:18080:8080 student-app:local
```

Перед запуском Ansible удалить временный контейнер:

```bash
docker rm -f student-app-local
```

### Развертывание через Ansible

```bash
source .venv/bin/activate
export ANSIBLE_CONFIG="$PWD/ansible.cfg"
mkdir -p .venv/collections
ansible-galaxy collection install community.docker:5.4.1
ansible-playbook -i localhost, --syntax-check ansible/deploy.yml
ansible-playbook -i localhost, ansible/deploy.yml \
  -e "image_name=student-app:local app_port=18080"
```

### Проверка приложения

- http://localhost:18080/health
- http://localhost:18080/add?a=2&b=3

```bash
curl --fail http://127.0.0.1:18080/health
```

### Параметры Jenkins

| Параметр | Значение по умолчанию |
|---|---|
| REPO_URL | https://github.com/LiamChh/cicd-demo-app.git |
| GIT_BRANCH | master |
| RUN_TESTS | true |
| DEPLOY | false |
| APP_PORT | 18080 |

Развертывание без тестирования запрещено.

### Удаление учебного контейнера

```bash
docker rm -f student-app
```

### Архитектура

Jenkins, Docker и Ansible работают на одном компьютере.
Ansible использует localhost и connection: local.
SSH и удаленный сервер не требуются.
