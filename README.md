# Python Course

Learning materials, examples, and homework assignments for a Python course.

## Project structure

- `lessons/` - course lessons organized by number and topic;
- `topics/` - additional examples covering individual Python topics;
- `homework/modules_and_packages/` - homework covering modules and packages;
- `homework/archives/` - original homework archives.
## Virtual environment

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

## Running the examples

Run commands from the project root:

```powershell
python -X utf8 homework/modules_and_packages/main.py
python lessons/lesson_01_basics.py
python topics/collections.py
```
