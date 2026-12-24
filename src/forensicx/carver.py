
from pathlib import Path

FORMATS = {
    "jpg": (b"\xff\xd8\xff", b"\xff\xd9"),
    "pdf": (b"%PDF-", b"%%EOF")
}


def carve_files(image_path, output_dir="recovered"):

    image = Path(image_path)

    if image.stat().st_size > 50 * 1024 * 1024:
        raise ValueError("Sample exceeds 50 MB limit")

    data = image.read_bytes()

    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)

    recovered = []

    for extension, (header, footer) in FORMATS.items():

        position = 0

        while True:

            start = data.find(header, position)

            if start == -1:
                break

            end = data.find(footer, start + len(header))

            if end == -1:
                break

            end += len(footer)

            filename = output / f"carved_{start}.{extension}"

            with filename.open("xb") as file:
                file.write(data[start:end])

            recovered.append({
                "File": str(filename),
                "Start Offset": start,
                "End Offset": end,
                "Size": end - start
            })

            position = end

    return recovered
