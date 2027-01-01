"""Build four public reports and an optional offline portfolio from reviewed Git blobs."""
from argparse import ArgumentParser
from pathlib import Path
import subprocess
from shutil import copyfile

ROOT = Path(__file__).resolve().parents[1]
# Each value is the Git blob ID of docs/index.html in the linked public repository.
SOURCES = {
    "game": ("GameIP-Market-Analysis", "eee683c53b3db926e666a564da4e52309a2abed5"),
    "pet": ("pet-loss-and-remembrance", "4814a5b553a68c737bd3fd1cc0c895628ceb0d86"),
    "mercari": ("mercari-marketplace-analysis", "912efe2e22a4fea6e3fce008a13a22ab579c3a52"),
    "housing": ("housing-price-validation", "036b16e619065e084f3e09648bac94e1d023ab96"),
}
PET_SITE = "https://helloaiden-ai.github.io/pet-loss-and-remembrance/"
PET_FILES = {
    "research.html": "8baabbd5581aa0cc898c5d774472382c3fc8c959",
    "brief.pdf": "47a3211c10922cc514a52474eb1786a8b74a04ec",
    "memorial-concepts.jpg": "24f52f3b4ab4da96e674c1f4b13fac234390974f",
}

HEAD = """<link rel="icon" href="../assets/mark.svg" type="image/svg+xml">
<style>
.portfolio-links{background:#faf9f2;color:#132f28;border-bottom:1px solid #cdd4c8;display:flex;flex-wrap:wrap;
align-items:center;justify-content:space-between;gap:12px;padding:13px max(5%,(100vw - 1120px)/2);
font:600 15px/1.5 "Segoe UI",Arial,sans-serif}
.portfolio-links a{color:inherit;text-decoration:none}
.portfolio-links a:hover,.portfolio-links a:focus-visible{text-decoration:underline;text-underline-offset:4px}
@media(max-width:450px){.portfolio-links{font-size:13px}}
@media print{.portfolio-links{display:none}}
</style>
"""


def reviewed_file(folder, file, expected):
    git = ["git", "-C", str(folder)]
    blob = subprocess.check_output(git + ["rev-parse", "HEAD:docs/" + file], text=True).strip()
    if blob != expected:
        raise ValueError(f"Review the public export of {folder.name}/{file} before changing its pinned blob")
    return subprocess.check_output(git + ["cat-file", "blob", expected])


def generate(key, folder):
    name, expected = SOURCES[key]
    source = reviewed_file(folder, "index.html", expected).decode("utf-8")
    if source.count("<body>") != 1 or source.count("</head>") != 1:
        raise ValueError(f"Check the markup of {name}")
    head = HEAD
    if key == "pet":
        head += f'<link rel="canonical" href="{PET_SITE}">\n'
        for file in PET_FILES:
            # The case uses these assets in HTML, CSS and a legacy fragment redirect.
            source = source.replace(file, PET_SITE + file)
    bar = (f'<div class="portfolio-links" role="navigation" aria-label="Portfolio">'
           f'<a href="../index.html#{key}">← Back to portfolio</a>'
           f'<a href="https://github.com/helloaiden-ai/{name}">View on GitHub ↗</a></div>')
    return source.replace("</head>", head + "</head>").replace("<body>", "<body>\n" + bar + "\n")


def offline_copy(destination, pages, extras):
    """Keep the live study links on the website, bundle local copies in the offline edition."""
    destination = destination.resolve()
    if destination == ROOT or ROOT in destination.parents:
        raise ValueError("Choose a separate output directory outside this repository")
    reports = destination / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    for file in extras:
        home = home.replace(PET_SITE + file, "reports/" + file)
    (destination / "index.html").write_text(home, encoding="utf-8", newline="\n")
    for key, page in pages.items():
        if key == "pet":
            for file in extras:
                page = page.replace(PET_SITE + file, file)
        (reports / (key + ".html")).write_text(page, encoding="utf-8", newline="\n")
    for name, data in extras.items():
        if name == "research.html":
            data = data.replace(b'href="index.html', b'href="pet.html')
        (reports / name).write_bytes(data)
    public = [ROOT / "LICENSE", ROOT / "THIRD_PARTY_NOTICES.md"]
    public.extend(f for f in (ROOT / "assets").rglob("*")
                  if f.is_file() and f.suffix in {".js", ".css", ".svg", ".woff2", ".txt"})
    for file in public:
        dest = destination / file.relative_to(ROOT)
        dest.parent.mkdir(parents=True, exist_ok=True)
        copyfile(file, dest)


def main():
    parser = ArgumentParser(description=__doc__)
    for key, (repo, _) in SOURCES.items():
        parser.add_argument("--" + key, type=Path, default=ROOT.parent / repo)
    parser.add_argument("--offline", type=Path, help="Also write a complete offline edition here")
    args = vars(parser.parse_args())
    output = args.pop("offline")
    extras = {name: reviewed_file(args["pet"], name, blob) for name, blob in PET_FILES.items()}
    result = {key: generate(key, path) for key, path in args.items()}
    (ROOT / "reports").mkdir(exist_ok=True)
    for key, page in result.items():
        (ROOT / "reports" / (key + ".html")).write_text(page, encoding="utf-8", newline="\n")
    if output:
        offline_copy(output, result, extras)


if __name__ == "__main__":
    main()
