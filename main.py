"""Copy the pre-rendered entry.png front page to /output/entry.png."""

import os
import shutil
import tempfile


def main() -> None:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    src_path = os.path.join(base_dir, "entry.png")
    out_dir = "/output"
    dst_path = os.path.join(out_dir, "entry.png")

    with open(src_path, "rb") as f:
        png_bytes = f.read()

    os.makedirs(out_dir, exist_ok=True)

    try:
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp_path = os.path.join(tmp_dir, "entry.png")
            with open(tmp_path, "wb") as f:
                f.write(png_bytes)
            shutil.copyfile(tmp_path, dst_path)
    except OSError:
        with open(dst_path, "wb") as f:
            f.write(png_bytes)


if __name__ == "__main__":
    main()
