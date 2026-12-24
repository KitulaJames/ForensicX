
# ForensicX

A Python-based Digital Forensics Investigation Toolkit
for digital evidence analysis, integrity verification,
signature-based file carving, and forensic reporting.

## Developer

- Name: Kitula James
- Field: Cyber Security and Digital Forensic Engineering
- University: University of Dodoma (UDOM), Tanzania
- Version: 1.0

## Features

- MD5 and SHA-256 hash calculation
- File signature identification
- Filesystem metadata extraction
- Evidence integrity verification
- JPEG and PDF signature-based file carving
- Automatic investigation session directories
- TXT and JSON forensic report generation
- Interactive command-line interface
- Automated unit testing

## Requirements

- Python 3.8 or newer
- Linux recommended
- No external Python dependencies

## Installation

Clone the repository and enter the project directory.

    git clone https://github.com/kitulaJames/ForensicX.git
    cd ForensicX

Create and activate a virtual environment.

    python3 -m venv venv
    source venv/bin/activate

## Usage

    python src/forensicx/main.py

### Main Menu

    [1] Analyze Evidence
    [2] Verify Evidence Integrity
    [3] File Carving
    [4] Generate Forensic Report
    [0] Exit

## Automated Testing

    python -m unittest discover -s tests -v

Initial test results: 10 passed, 0 failed.

## Project Structure

    ForensicX/
    ├── src/
    │   └── forensicx/
    │       ├── __init__.py
    │       ├── main.py
    │       ├── hashing.py
    │       ├── identifier.py
    │       ├── metadata.py
    │       ├── integrity.py
    │       ├── carver.py
    │       └── reporter.py
    ├── tests/
    │   └── test_forensicx.py
    ├── .gitignore
    ├── requirements.txt
    └── README.md

## Limitations

- File carving is limited to 50 MB input images.
- Fragmented files are not supported.
- Signature matches do not guarantee valid file structures.
- Reports do not implement a complete chain of custody.
- This toolkit is an educational forensic prototype.

## Ethical Use

Use ForensicX only on evidence you own or are
authorized to examine.

Use forensic copies to preserve original evidence.

## Future Improvements

- Additional file signature support
- Memory-efficient file carving
- PDF report generation
- EXIF metadata extraction
- Chain of custody documentation
- Expanded automated testing

## Screenshots

### 1. Main Menu
![Main Menu](screenshots/main-menu.png)

### 2. Digital Evidence Analysis
![Evidence Analysis](screenshots/evidence-analysis.png)

### 3. Evidence Integrity Verification
![Integrity Verification](screenshots/integrity-verification.png)

### 4. File Carving Engine
![File Carving](screenshots/file-carving.png)

### 5. Automated Forensic Reporting
![Report Generation](screenshots/report-generation.png)

### 6. Automated Unit Testing
![Automated Testing](screenshots/automated-tests.png)
