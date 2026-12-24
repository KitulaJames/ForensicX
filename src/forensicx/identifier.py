
SIGNATURES = {
    b"\x89PNG\r\n\x1a\n": "PNG Image",
    b"\xff\xd8\xff": "JPEG Image",
    b"%PDF-": "PDF Document",
    b"PK\x03\x04": "ZIP-based File",
    b"GIF87a": "GIF Image",
    b"GIF89a": "GIF Image",
    b"\x7fELF": "ELF Executable",
    b"BM": "BMP Image"
}


def identify_file(file_path):
    with open(file_path, "rb") as file:
        header = file.read(16)

    for signature, file_type in SIGNATURES.items():
        if header.startswith(signature):
            return file_type

    return "Unknown File Type"
