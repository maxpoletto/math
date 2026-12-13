"""Copy static web content. The Mandelbrot compiler runs next."""

from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "build" / "math"
SKIP_DIRS = {"build", "doc", "docs", "node_modules"}
WEB_TYPES = {
    ".html", ".css", ".js", ".mjs", ".pdf", ".woff", ".woff2",
    ".avif", ".gif", ".ico", ".jpeg", ".jpg", ".png", ".svg", ".webp",
}


def web_files(directory):
    for path in directory.iterdir():
        if path.name.startswith(".") or path.is_symlink():
            continue
        if path.is_dir():
            if path.name not in SKIP_DIRS:
                yield from web_files(path)
        elif path.is_file() and path.suffix.lower() in WEB_TYPES:
            # A local make in mb/slow may have left stale compiler output.
            if path.suffix == ".js" and path.with_suffix(".ts").is_file():
                continue
            yield path


def build():
    if OUTPUT.resolve() != OUTPUT:
        raise SystemExit(f"Refusing to build through a symlink at {OUTPUT}")
    sources = list(web_files(ROOT))
    if ROOT / "index.html" not in sources:
        raise SystemExit("Missing index.html")
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    for source in sources:
        destination = OUTPUT / source.relative_to(ROOT)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)


if __name__ == "__main__":
    build()
