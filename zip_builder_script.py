import os
import zipfile

PROJECT_DIR = "customer-complaint-management-system"
ZIP_FILENAME = "customer-complaint-management-system.zip"

FILES = [
    ".gitignore",
    "README.md",
    "index.html",
]


def create_project_zip():
    os.makedirs(PROJECT_DIR, exist_ok=True)
    missing = [f for f in FILES if not os.path.exists(f)]
    if missing:
        raise FileNotFoundError(f"Missing required project files in current directory: {missing}")

    with zipfile.ZipFile(ZIP_FILENAME, "w", zipfile.ZIP_DEFLATED) as zf:
        for fname in FILES:
            arcname = os.path.join(PROJECT_DIR, fname)
            zf.write(fname, arcname=arcname)

    print(f"Successfully created {ZIP_FILENAME} containing {PROJECT_DIR}/")


if __name__ == "__main__":
    create_project_zip()