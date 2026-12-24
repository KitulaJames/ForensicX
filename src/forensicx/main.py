
from hashing import calculate_hashes
from identifier import identify_file
from metadata import extract_metadata
from integrity import verify_integrity
from carver import carve_files
from reporter import generate_report
from datetime import datetime, timezone


def analyze_evidence():

    file_path = input("Enter evidence file path: ")

    metadata = extract_metadata(file_path)
    hashes = calculate_hashes(file_path)
    file_type = identify_file(file_path)

    print("\n[+] FILE IDENTIFICATION")
    print("Detected Type:", file_type)

    print("\n[+] EVIDENCE HASHES")
    print("MD5    :", hashes["MD5"])
    print("SHA256 :", hashes["SHA256"])

    print("\n[+] FILE METADATA")

    for key, value in metadata.items():
        print(f"{key:20}: {value}")


def check_integrity():

    file_path = input("Enter evidence file path: ")
    original_hash = input("Enter original SHA-256 hash: ")

    result = verify_integrity(file_path, original_hash)

    print("\n[+] INTEGRITY VERIFICATION")
    print("Original Hash:", result["Original Hash"])
    print("Current Hash :", result["Current Hash"])

    if result["Verified"]:
        print("[+] INTEGRITY VERIFIED")
        print("[+] File content is unchanged.")
    else:
        print("[-] INTEGRITY FAILED")
        print("[-] Hash mismatch detected.")


def recover_files():

    image_path = input("Enter forensic image path: ")

    timestamp = datetime.now(timezone.utc).strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    output_dir = f"recovered/session_{timestamp}"

    print("\n[+] Scanning forensic image...")

    results = carve_files(image_path, output_dir)

    if not results:
        print("[-] No supported file candidates found.")
        return

    for number, result in enumerate(results, 1):

        print(f"\n[+] Recovered Candidate {number}")
        print("-" * 50)

        for key, value in result.items():
            print(f"{key:15}: {value}")

    print(f"\n[+] Total candidates recovered: {len(results)}")
    print("[+] Output directory:", output_dir)


def create_report():

    file_path = input("Enter evidence file path: ")
    investigator = input("Enter investigator name: ").strip()

    if not investigator:
        raise ValueError("Investigator name is required")

    print("\n[+] Generating forensic report...")

    txt_path, json_path = generate_report(
        file_path, investigator
    )

    print("[+] REPORT GENERATED SUCCESSFULLY")
    print("TXT Report :", txt_path)
    print("JSON Report:", json_path)


def main():

    print("=" * 55)
    print("              FORENSICX v1.0")
    print("       Digital Evidence Analysis Tool")
    print("       Developed by Kitula James")
    print("=" * 55)

    while True:

        print("\n[1] Analyze Evidence")
        print("[2] Verify Evidence Integrity")
        print("[3] File Carving")
        print("[4] Generate Forensic Report")
        print("[0] Exit")

        choice = input("\nSelect an option: ")

        try:

            if choice == "1":
                analyze_evidence()

            elif choice == "2":
                check_integrity()

            elif choice == "3":
                recover_files()

            elif choice == "4":
                create_report()

            elif choice == "0":
                print("Exiting ForensicX...")
                break

            else:
                print("Invalid option.")

        except (OSError, ValueError) as error:
            print("[-] Error:", error)


if __name__ == "__main__":
    main()
