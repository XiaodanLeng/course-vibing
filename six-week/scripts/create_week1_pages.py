"""
create_week1_pages.py - Create the Week 1 workshop pages and module in a Canvas course.

Usage (run from the top folder of the project):
    python scripts/create_week1_pages.py             # dry run: shows what would happen, changes nothing
    python scripts/create_week1_pages.py --confirm   # uploads images, creates pages and the module

What it does with --confirm:
  1. Uploads the diagrams in pages/week1/images/ to the course Files folder
     "Workshop images/Week 1" (skips any file already there with the same name).
  2. Creates one page per pages/week1/NN_name.html file. The title is the HTML
     comment on the file's first line. Pages are created UNPUBLISHED.
     A page whose title already exists is reported and left alone, never duplicated.
  3. Creates the module "Week 1: Set Up and Check Your Course" (unpublished) if
     it does not exist, and adds any page that is not in it yet, in file order.

Links between pages are written as {{page:key}} in the HTML and filled in with
each page's Canvas address. Image sources are written as images/<file> and filled
in with the uploaded file's Canvas address.

Everything the script prints is saved to run_outputs/create_week1_pages_log.txt.
Uses only canvasapi, python-dotenv and Python's standard library.
"""
import argparse
import os
import re
import sys
import traceback
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from canvasapi import Canvas

PAGES_DIR = Path("pages/week1")
IMAGES_DIR = PAGES_DIR / "images"
FILES_FOLDER = "Workshop images/Week 1"
MODULE_NAME = "Week 1: Set Up and Check Your Course"
REFERENCE_KEYS = {"errors", "security"}   # listed under a "Reference" text header in the module
LOG_PATH = Path("run_outputs/create_week1_pages_log.txt")

_log_lines = []


def say(message=""):
    print(message)
    _log_lines.append(str(message))


def write_log():
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    LOG_PATH.write_text("\n".join(_log_lines) + "\n", encoding="utf-8")


def connect():
    """Connect to Canvas and return the course (same steps as canvas_template.py)."""
    load_dotenv()
    canvas_url = os.getenv("CANVAS_URL")
    canvas_token = os.getenv("CANVAS_TOKEN")
    course_id_str = os.getenv("COURSE_ID")
    if not all([canvas_url, canvas_token, course_id_str]):
        raise ValueError(
            "Missing required environment variables!\n"
            "Please ensure CANVAS_URL, CANVAS_TOKEN and COURSE_ID are set "
            "(Codespaces secrets or a .env file)."
        )
    try:
        course_id = int(course_id_str)
    except ValueError:
        raise ValueError(f"COURSE_ID must be a number, but got: {course_id_str}")

    say(f"🔗 Connecting to Canvas: {canvas_url}")
    canvas = Canvas(canvas_url, canvas_token)
    course = canvas.get_course(course_id)
    say(f"✅ Course: {course.name} (ID {course.id})")
    return course


def slug(title):
    """Predict the page address Canvas makes from a title. Checked after creation."""
    s = title.lower().replace("&", " and ")
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    return re.sub(r"[\s-]+", "-", s).strip("-")


def read_pages():
    pages = []
    for path in sorted(PAGES_DIR.glob("[0-9][0-9]_*.html")):
        text = path.read_text(encoding="utf-8")
        first, _, body = text.partition("\n")
        m = re.fullmatch(r"<!--\s*(.+?)\s*-->", first.strip())
        if not m:
            raise ValueError(f"{path} must start with an HTML comment holding the page title.")
        key = path.stem.split("_", 1)[1]
        pages.append({"key": key, "file": path, "title": m.group(1), "body": body.strip(), "url": slug(m.group(1))})
    if not pages:
        raise FileNotFoundError(f"No page files found in {PAGES_DIR}/. Run this from the top folder of the project.")
    return pages


def render(body, pages, course_id, image_urls):
    by_key = {p["key"]: p["url"] for p in pages}

    def page_link(m):
        key = m.group(1)
        if key not in by_key:
            raise KeyError(f"Link to unknown page key '{key}'")
        return f"/courses/{course_id}/pages/{by_key[key]}"

    body = re.sub(r"\{\{page:([a-z0-9_]+)\}\}", page_link, body)
    for name, url in image_urls.items():
        body = body.replace(f'src="images/{name}"', f'src="{url}"')
    return body


def existing_page(course, title):
    wanted = title.strip().casefold()
    for p in course.get_pages(search_term=title):
        if p.title.strip().casefold() == wanted:
            return p
    return None


def find_folder_files(course):
    """Return {file name: file} already in the images folder, or {} if the folder doesn't exist."""
    for folder in course.get_folders():
        if folder.full_name.rstrip("/").endswith(FILES_FOLDER):
            return {f.display_name: f for f in folder.get_files()}
    return {}


def main():
    parser = argparse.ArgumentParser(description="Create the Week 1 workshop pages and module.")
    parser.add_argument("--confirm", action="store_true", help="Make the changes. Without it, nothing changes.")
    args = parser.parse_args()
    live = args.confirm

    say(f"Run started: {datetime.now():%Y-%m-%d %H:%M:%S}   {'LIVE' if live else 'DRY RUN'}")
    course = connect()
    pages = read_pages()
    counts = {"upload": 0, "create": 0, "skip": 0, "module_items": 0}

    # 1. Pages
    say("\n📄 Pages (created unpublished)")
    for p in pages:
        found = existing_page(course, p["title"])
        if found:
            p["url"] = found.url
            p["exists"] = True
            counts["skip"] += 1
            say(f"   Already exists, left alone: \"{p['title']}\" ({'published' if found.published else 'unpublished'})")
        else:
            p["exists"] = False
            counts["create"] += 1
            say(f"   {'Creating' if live else 'Would create'}: \"{p['title']}\"  <- {p['file']}")

    # 2. Images (only needed when a page will be created)
    image_urls = {}
    if counts["create"] == 0:
        say("\n🖼  Images: skipped, no new pages to create.")
    else:
        say(f"\n🖼  Images -> Files folder \"{FILES_FOLDER}\"")
        already = find_folder_files(course)
        for img in sorted(IMAGES_DIR.glob("*.png")):
            if img.name in already:
                f = already[img.name]
                image_urls[img.name] = f"/courses/{course.id}/files/{f.id}/preview"
                say(f"   Already there: {img.name}")
                continue
            counts["upload"] += 1
            if not live:
                say(f"   Would upload: {img.name} ({img.stat().st_size // 1024} KB)")
                continue
            ok, info = course.upload(str(img), parent_folder_path=FILES_FOLDER)
            if not ok:
                raise RuntimeError(f"Upload failed for {img.name}: {info}")
            image_urls[img.name] = f"/courses/{course.id}/files/{info['id']}/preview"
            say(f"   Uploaded: {img.name} (file {info['id']})")

    if live:
        for p in pages:
            if p["exists"]:
                continue
            created = course.create_page(wiki_page={
                "title": p["title"],
                "body": render(p["body"], pages, course.id, image_urls),
                "published": False,
            })
            p["page"] = created
            if created.url != p["url"]:
                say(f"   Note: Canvas named \"{p['title']}\" {created.url} (predicted {p['url']}); links will be updated.")
                p["url"] = created.url
                p["relink"] = True
        if any(p.get("relink") for p in pages):
            for p in pages:
                if "page" in p:
                    p["page"].edit(wiki_page={"body": render(p["body"], pages, course.id, image_urls)})
            say("   Links between pages updated to the addresses Canvas chose.")

    # 3. Module
    say(f"\n📦 Module \"{MODULE_NAME}\" (unpublished)")
    module = next((m for m in course.get_modules() if m.name == MODULE_NAME), None)
    present = set()
    if module:
        say("   Module already exists; only missing pages are added.")
        present = {getattr(i, "page_url", None) for i in module.get_module_items()}
    else:
        say(f"   {'Creating' if live else 'Would create'} the module.")
        if live:
            module = course.create_module(module={"name": MODULE_NAME})
            module.edit(module={"published": False})

    has_ref_header = bool(module) and any(
        getattr(i, "type", "") == "SubHeader" and i.title == "Reference" for i in module.get_module_items()
    )
    for p in pages:
        if p["url"] in present:
            continue
        if p["key"] in REFERENCE_KEYS and not has_ref_header:
            say(f"   {'Adding' if live else 'Would add'} text header: Reference")
            if live:
                module.create_module_item(module_item={"type": "SubHeader", "title": "Reference"})
            has_ref_header = True
        counts["module_items"] += 1
        say(f"   {'Adding' if live else 'Would add'}: {p['title']}")
        if live:
            module.create_module_item(module_item={"type": "Page", "page_url": p["url"]})

    say("\n" + "-" * 60)
    verb = "Done" if live else "Would"
    say(f"{verb}: upload {counts['upload']} image(s), create {counts['create']} page(s), "
        f"add {counts['module_items']} module item(s). Left alone: {counts['skip']} existing page(s).")
    if not live:
        say("🧪 DRY RUN: nothing was changed in Canvas. Run again with --confirm to apply.")
    else:
        say("Everything new is unpublished. Check it in Canvas before you publish.")
    say(f"Log: {LOG_PATH}")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        say("\n❌ Error occurred:")
        say(traceback.format_exc())
        write_log()
        sys.exit(1)
    write_log()
