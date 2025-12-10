# Pharmacy Management System

A desktop application built with **Python**, **PyQt5**, **Qt Designer**, **MySQL**, **PyMySQL**, **xlsxwriter**, and **pandas**.  
This system helps pharmacies manage clients, track debit/credit transactions, and generate periodic reports in Excel format.

---

## ✨ Features
- Client management (add, update, delete, search)
- Debit and credit tracking
- Export reports periodically to Excel
- User-friendly interface built with PyQt5
- MySQL database integration for secure data storage
- Packaged as a Windows executable installer using Inno Setup

---

## 🛠️ Tech Stack
- **Frontend:** PyQt5, Qt Designer
- **Backend:** Python
- **Database:** MySQL (via PyMySQL)
- **Reporting:** xlsxwriter, pandas
- **Packaging:** Inno Setup

---

## 📂 Project Structure

pharmacy-management-system/ │ ├── main.py              # Entry point of the application ├── ui/                  # Qt Designer .ui files ├── generated_ui/        # Auto-generated .py files from .ui ├── database/            # SQL scripts or connection helpers ├── reports/             # Generated Excel reports ├── installer/           # Inno Setup scripts (.iss) for packaging ├── requirements.txt     # Python dependencies



🔄 Development Workflow

  - Design UI in Qt Designer
Save the file as .ui (e.g., main_window.ui).
- Convert .ui to .py
pyuic5 -x ui/main_window.ui -o generated_ui/main_window.py
  - Integrate in Python code
Import the generated class and use it in your application.
- Commit both .ui and .py files
Keep .ui files in version control so collaborators can edit them visually


📦 Packaging with Inno Setup
To distribute the application as a Windows installer:
- Convert Python to EXE
Use  pyinstaller to generate an executable:
pyinstaller --onefile main.py
- Create Inno Setup Script (.iss)
Define installer settings such as:
- Application name and version
- Output directory
- Files to include (the .exe, dependencies, icons, etc.)
- Start menu and desktop shortcuts

- Compile Installer
Open the .iss script in Inno Setup Compiler and build the installer.
This produces a .exe installer that users can run to install the application like any other Windows program.





