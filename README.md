# MyProject

Project description.

## Setup & Environment

### Clone repository (including `scripts` submodule)
```bash
git clone --recurse-submodules <repo-url>
```

### Initialize a new project from template
```bash
python scripts/init_project.py <new_package_name>
```

### Linux
Create and activate the virtual environment:
```bash
source ./scripts/create_python_venv_linux.sh
```
Activate an existing environment:
```bash
source ./scripts/activate_linux_venv.sh
```

### Windows (PowerShell)
Create and activate the virtual environment:
```powershell
.\scripts\create_python_venv_win.ps1
```
Activate an existing environment:
```powershell
.\scripts\activate_win_venv.ps1
```

## Usage

After activating the virtual environment:
```bash
python -m myproject
```
Or using the installed console entry point:
```bash
my-app
```

### Start with a specific language (Linux)
```bash
LANG=it_IT.UTF-8 python -m myproject
LANG=en_US.UTF-8 python -m myproject
```

## Development

### Linting & Formatting (Ruff)
```bash
ruff check .
ruff format .
```

### Run Unit Tests (Pytest)
```bash
pytest
```

### Translations (`gettext`)
Extract translatable strings into `.po` files (Windows PowerShell):
```powershell
.\scripts\create_translation_files.ps1
```
Compile `.po` into `.mo`:
```bash
msgfmt files/locale/it_IT/LC_MESSAGES/main.po -o files/locale/it_IT/LC_MESSAGES/main.mo
msgfmt files/locale/en_US/LC_MESSAGES/main.po -o files/locale/en_US/LC_MESSAGES/main.mo
```

## Build Windows Executable & Installer (Optional)
```powershell
.\scripts\create_exe.ps1
python .\scripts\compile_installforge.py
```
