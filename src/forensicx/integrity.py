
import re
from hashing import calculate_hashes


def verify_integrity(file_path, original_hash):

    original_hash = original_hash.strip().lower()

    if not re.fullmatch(r"[0-9a-f]{64}", original_hash):
        raise ValueError("Invalid SHA-256 hash")

    current_hash = calculate_hashes(file_path)["SHA256"]

    return {
        "Original Hash": original_hash,
        "Current Hash": current_hash,
        "Verified": original_hash == current_hash
    }
