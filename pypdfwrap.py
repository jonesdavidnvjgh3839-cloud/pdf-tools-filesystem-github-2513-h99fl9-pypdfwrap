"""pypdfwrap - a Python wrapper around several PDF text extractors."""

import subprocess
import sys
from pathlib import Path


class PyPdfWrap:
    """Wrapper exposing a unified API for extracting text from PDF files."""

    def __init__(self, backend: str = "auto") -> None:
        self.backend = backend

    def _run_backend(self, pdf: Path) -> str:
        if self.backend == "pdftotext":
            out = subprocess.check_output(["pdftotext", str(pdf), "-"])
            return out.decode("utf-8", errors="replace")
        return ""

    def extract(self, pdf_path: str) -> str:
        pdf = Path(pdf_path)
        if not pdf.exists():
            raise FileNotFoundError(pdf_path)
        return self._run_backend(pdf)


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: pypdfwrap <file.pdf>", file=sys.stderr)
        return 2
    wrap = PyPdfWrap()
    print(wrap.extract(sys.argv[1]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
