
import json
from pathlib import Path
from datetime import datetime, timezone

from hashing import calculate_hashes
from identifier import identify_file
from metadata import extract_metadata


def generate_report(file_path, investigator):

    now = datetime.now(timezone.utc)
    case_id = now.strftime("FX-%Y%m%d-%H%M%S-%f")

    metadata = extract_metadata(file_path)
    hashes = calculate_hashes(file_path)
    file_type = identify_file(file_path)

    report = {
        "Tool": "ForensicX v1.0",
        "Case ID": case_id,
        "Investigator": investigator,
        "Analysis Time": now.isoformat(),
        "Detected Type": file_type,
        "Hashes": hashes,
        "Metadata": metadata
    }

    output = Path("reports")
    output.mkdir(parents=True, exist_ok=True)

    json_path = output / f"{case_id}.json"
    txt_path = output / f"{case_id}.txt"

    with json_path.open("x", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    with txt_path.open("x", encoding="utf-8") as file:

        file.write("=" * 60 + "\n")
        file.write("FORENSICX - DIGITAL FORENSIC REPORT\n")
        file.write("=" * 60 + "\n\n")

        for key, value in report.items():

            if isinstance(value, dict):

                file.write(f"\n[{key.upper()}]\n")

                for field, data in value.items():
                    file.write(f"{field}: {data}\n")

            else:
                file.write(f"{key}: {value}\n")

        file.write("\n" + "=" * 60 + "\n")
        file.write("END OF REPORT\n")

    return str(txt_path), str(json_path)
