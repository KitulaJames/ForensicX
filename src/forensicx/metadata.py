
import os
import stat
from datetime import datetime, timezone


def extract_metadata(file_path):
    info = os.stat(file_path)

    return {
        "File Name": os.path.basename(file_path),
        "Absolute Path": os.path.abspath(file_path),
        "Extension": os.path.splitext(file_path)[1],
        "Size (Bytes)": info.st_size,
        "Last Modified": datetime.fromtimestamp(
            info.st_mtime, timezone.utc
        ).isoformat(),
        "Last Accessed": datetime.fromtimestamp(
            info.st_atime, timezone.utc
        ).isoformat(),
        "Metadata Changed": datetime.fromtimestamp(
            info.st_ctime, timezone.utc
        ).isoformat(),
        "Permissions": stat.filemode(info.st_mode)
    }
