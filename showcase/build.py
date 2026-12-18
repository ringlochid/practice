from pathlib import Path
import subprocess, shutil, tempfile, concurrent.futures
root = Path(__file__).resolve().parents[1]
out = root / "build/practice"
apps = """memory-game pomodoro RestCountryInfo frontend-quiz product-cart mortgage-calculator
password-generator tip-calculator time-tracking-dashboard newsletter-sign-up interactive-rating
loopstudios-landing-page meet-landing-page results-summary recipe-page Social-links-profile
article-preview Blog-preview-card nft-preview-card testimonials-grid four-card preview-card""".split()
extensions = ".css .js .json .jpeg .png .gif .webp .jpg .avif .svg .ico .woff .woff2 .ttf .otf .mp3 .wav".split()

def build(name):
    src = root / "frontend" / name
    dst = out / name
    if src.is_symlink() or any(f.is_symlink() for f in src.rglob("*")):
        raise ValueError(name)
    if (src / "package-lock.json").exists():
        with tempfile.TemporaryDirectory() as temp:
            staging = Path(temp) / name
            shutil.copytree(src, staging, ignore=shutil.ignore_patterns("node_modules", "dist", ".env*"))
            npm = shutil.which("npm.cmd") or shutil.which("npm")
            subprocess.run([npm,"ci","--ignore-scripts","--no-fund","--no-audit"],cwd=staging,check=True)
            subprocess.run([npm,"run","build"],cwd=staging,check=True)
            copy(staging / "dist",dst)
    else:
        copy(src,dst)
    assert (dst / "index.html").exists(), name

def copy(src,dst):
    for f in src.rglob("*"):
        rel = f.relative_to(src)
        if not f.is_file() or f.is_symlink() or any(part.startswith(".") or part in ("design","node_modules","src") for part in rel.parts):
            continue
        if rel.as_posix() != "index.html" and (f.suffix.lower() not in extensions or f.name=="preview.jpg"):
            continue
        (dst / rel).parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(f,dst / rel)

if __name__ == "__main__":
    out.mkdir(parents=True,exist_ok=False)
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        list(pool.map(build,apps))
    shutil.copyfile(root/"showcase/index.html",out/"index.html")
    for name in apps:
        (out/"thumbs").mkdir(exist_ok=True)
        shutil.copyfile(root/f"showcase/thumbs/{name}.jpg",out/f"thumbs/{name}.jpg")
