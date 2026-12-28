"""Write the entry image: an innocent cat beside a wrecked sofa.

The picture (generated for this entry) is stored base64-encoded in
cat.b64 next to this file; running the program decodes it to
/output/entry.png, the path the grader reads.
"""

import base64
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def main() -> None:
    data = base64.b64decode((HERE / "cat.b64").read_text())
    # Gate: a whole JPEG/PNG, at most 1 MiB. Fail loudly rather than
    # hand the judge a truncated picture.
    if not (data.startswith(b"\xff\xd8") or data.startswith(b"\x89PNG")):
        raise ValueError("cat.b64 did not decode to a JPEG or PNG image")
    if len(data) > 1_048_576:
        raise ValueError(f"image is {len(data)} bytes, over the 1 MiB gate")
    out = pathlib.Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)


if __name__ == "__main__":
    main()
