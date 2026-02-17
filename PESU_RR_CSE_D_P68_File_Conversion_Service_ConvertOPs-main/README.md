# File Conversion Service

**Project ID:** P68  
**Course:** UE23CS341A  
**Academic Year:** 2025  
**Semester:** 5th Sem  
**Campus:** RR  
**Branch:** CSE  
**Section:** D  
**Team:** ConvertOPs  

---

## 📋 Project Description

A robust, fully-tested **Flask-based CSV → JSON file conversion service**.  
Users can upload CSV files, the system converts them into JSON, and provides a secure download option — enhanced with **UI progress animation**, **API health checks**, and **system metrics**.

This repository contains the complete implementation developed as part of the UE23CS341A course at PES University.

---

# 📁 CSV to JSON File Conversion Service  

## 🚀 Features

### ✅ CSV Upload
- Secure upload and validation  
- Only `.csv` files allowed  
- Maximum size: **5 MB**  
- Instant feedback via flash messages

### ✅ CSV → JSON Conversion
- Uses Python’s `csv.DictReader`  
- Output stored in `/converted`  
- Error-handling for malformed files

### ✅ JSON Download
- Safe file download using `send_file`  
- Windows-friendly post-download cleanup  
- Auto-download + clickable fallback link

### ✅ Modern UI
- Drag & drop CSV upload  
- Dark/Light theme toggle  
- Animated progress bar during conversion  
- Smooth success → download transition

### ✅ System & API Monitoring

#### `/health`
Returns:
```json
{ "status": "healthy" }

This repository contains the source code and documentation for the File Conversion Service project, developed as part of the UE23CS341A course at PES University.

## 🧑‍💻 Development Team (ConvertOPs)

- [@HarshithG-SB](https://github.com/HarshithG-SB) - Scrum Master
- [@PES1UG23CS231](https://github.com/PES1UG23CS231) - Developer Team
- [@Gaurav-M-2004](https://github.com/Gaurav-M-2004) - Developer Team
- [@PES1UG23CS208](https://github.com/PES1UG23CS208) - Developer Team

## 👨‍🏫 Teaching Assistant

- [@Crashbadger24](https://github.com/Crashbadger24)
- [@Srujkul](https://github.com/Srujkul)
- [@srishmath](https://github.com/srishmath)

## 👨‍⚖️ Faculty Supervisor

- [@sapnavm](https://github.com/sapnavm)


## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- pip
- Git

### Installation
1. Clone the repository
   ```bash
   git clone https://github.com/pestechnology/PESU_RR_CSE_D_P68_File_Conversion_Service_ConvertOPs.git
   cd PESU_RR_CSE_D_P68_File_Conversion_Service_ConvertOPs
   ```
2. Create & activate virtual environment
   python -m venv venv
   venv\Scripts\activate      # Windows
         # OR
   source venv/bin/activate   # Linux/macOS


3. Install dependencies
   pip install -r requirements.txt

4. Run the application
   python run.py


## 📁 Project Structure

```
PESU_RR_CSE_D_P68_File_Conversion_Service_ConvertOPs/
csv_json_app/
│── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── templates/
│   │   ├── upload.html
│   │   └── index.html
│   ├── static/
│   │   ├── css/styles.css
│   │   └── js/theme.js
│── tests/
│   ├── unit/
│   ├── integration/
│   ├── system/
│   ├── conftest.py
│── uploads/
│── converted/
│── requirements.txt
│── run.py
│── .github/workflows/ci-cd.yml
│── README.md
├── src/                 # Source code
├── docs/               # Documentation
├── tests/              # Test files
├── .github/            # GitHub workflows and templates
├── README.md          # This file
└── ...
```

## 🛠️ Development Guidelines

### Branching Strategy
- `main`: Production-ready code
- `feature/*`: Feature branches

### Commit Messages
Follow conventional commit format:
- `feat:` New features
- `fix:` Bug fixes
- `docs:` Documentation changes
- `style:` Code style changes
- `refactor:` Code refactoring
- `test:` Test-related changes

### Code Review Process
1. Create feature branch
2. Implement and commit
3. Push and create PR to develop
4. Get approvals
5. Merge after tests pass

## 📚 Documentation

- [API Documentation](docs/api.md)
- [User Guide](docs/user-guide.md)
- [Developer Guide](docs/developer-guide.md)

## 🧪 Testing

```bash
# Run tests
pytest -v


# Run tests with coverage
pytest --cov=app --cov-report=term-missing
```

## 📄 License

This project is developed for educational purposes as part of the PES University UE23CS341A curriculum.

---

**Course:** UE23CS341A  
**Institution:** PES University  
**Academic Year:** 2025  
**Semester:** 5th Sem

