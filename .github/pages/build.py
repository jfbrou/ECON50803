"""Assemble the public ECON 50803 materials from the repository root."""
from datetime import datetime, timezone
from html import escape
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / "_site"
ARTICLES = {
    "ai-productivity-boom-economist": ("The AI productivity boom is not here (yet)", "The Economist"),
    "ai-shift-ft": ("The AI Shift: If AI is coming for junior lawyers’ jobs, why does their pay keep going up?", "Financial Times"),
    "attack-iran-economist": ("An attack on the world economy", "The Economist"),
    "black-holes-vox": ("North Korea's economy: The study of economic black holes", "VoxDev"),
    "china-gdp-blackout-ft": ("China’s GDP blackout isn’t fooling anyone", "Financial Times"),
    "citrini-ft": ("The Citrini fuss exposes a market looking for an excuse to fall", "Financial Times"),
    "citrini": ("The 2028 Global Intelligence Crisis", "Citrini Research"),
    "dark-shipping-cepr": ("Charting the uncharted: The (un)intended consequences of oil sanctions and dark shipping", "VoxEU / CEPR"),
    "night-lights-dictators-economist": ("A study of lights at night suggests dictators lie about economic growth", "The Economist"),
    "oil-price-war-ft": ("The oil price war", "Financial Times"),
    "robin-hood-economist": ("The Robin Hood state is coming for the rich", "The Economist"),
    "sex-drugs-gdp-economist": ("Sex, drugs and GDP", "The Economist"),
}


def collect(site, source, url):
    with source.open("rb") as stream:
        if stream.read(5) != b"%PDF-":
            raise ValueError(f"Invalid PDF: {source}")
    dest = site / url
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, dest)


def assemble(site):
    decks, exercises, readings = [], [], []
    article_files = {p.stem for p in (ROOT / "articles").glob("*.pdf")}
    if article_files != ARTICLES.keys():
        raise ValueError(f"Update article titles for {article_files ^ ARTICLES.keys()}")
    for n in range(1, 7):
        stem = f"s{n}"
        source = (ROOT / "slides" / stem / f"{stem}.tex").read_text()
        title = re.search(r"^\\title\{([^{}]+)\}$", source, re.MULTILINE)
        if not title or rf"\date{{Séance {n}}}" not in source:
            raise ValueError(f"Missing course title or séance number in {stem}")
        label = f"Séance {n} — {escape(title[1])}"
        collect(site, ROOT / "build" / "slides" / f"{stem}.pdf", f"{stem}.pdf")
        decks.append(f'<li><a href="{stem}.pdf">{label}</a></li>')
        if n <= 5:
            base = f"exercices/exercices_{stem}"
            if rf"\exerciseseance{{{n}}}{{{title[1]}}}" not in (ROOT / f"{base}.tex").read_text():
                raise ValueError(f"Exercise cover disagrees with {stem}")
            for suffix in (".pdf", "_solutions.pdf"):
                collect(site, ROOT / (base + suffix), base + suffix)
            exercises.append(
                f'<li><a href="{base}.pdf">{label}</a> · '
                f'<a class="solution" href="{base}_solutions.pdf" '
                f'aria-label="Solutions de la séance {n}">Solutions</a></li>'
            )
    for stem, (title, outlet) in ARTICLES.items():
        url = f"articles/{stem}.pdf"
        collect(site, ROOT / url, url)
        readings.append(f'<li><a href="{url}">{escape(title)} — {escape(outlet)}</a></li>')
    project = "project/projet_session_A2026.pdf"
    collect(site, ROOT / project, project)
    collect(site, ROOT / project, "project/projet_session.pdf")
    html = Path(__file__).with_name("index.html").read_text()
    for token, value in {
        "LINKS": "\n".join(decks), "EXERCISES": "\n".join(exercises),
        "ARTICLES": "\n".join(readings), "DATE": datetime.now(timezone.utc).date().isoformat(),
    }.items():
        html = html.replace(f"%%{token}%%", value)
    (site / "index.html").write_text(html)


def main():
    build = ROOT / "build"
    build.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=build) as scratch:
        release = Path(scratch) / "site"
        previous = Path(scratch) / "previous"
        assemble(release)
        if SITE.exists():
            SITE.rename(previous)
        try:
            release.rename(SITE)
        except OSError:
            if previous.exists():
                previous.rename(SITE)
            raise


if __name__ == "__main__":
    main()
