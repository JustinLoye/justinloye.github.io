import os
import re
from scholarly import scholarly


def slugify(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = text.strip("-")
    return text


output_dir = "publications_md"
os.makedirs(output_dir, exist_ok=True)

author_id = "iiHU0fAAAAAJ"
author = scholarly.search_author_id(author_id)
author = scholarly.fill(author, sections=["publications"])

for pub in author["publications"]:
    pub_filled = scholarly.fill(pub)
    bib = pub_filled.get("bib", {})
    title = bib.get("title", "No Title")
    year = bib.get("year", "0000")
    date = f"{year}-01-01"
    venue = bib.get("journal", bib.get("conference", ""))
    abstract = bib.get("abstract", "")

    if abstract:
        excerpt = abstract.split(". ")[0].strip() + "."
    else:
        excerpt = "Abstract not available."

    paperurl = bib.get("eprint_url", bib.get("url", ""))
    slidesurl = ""
    bibtex = pub_filled.get("bibtex", "")

    bib_filename = slugify(title) + ".bib"
    with open(os.path.join(output_dir, bib_filename), "w") as f:
        f.write(bibtex)
    bibtexurl = f"/files/{bib_filename}"

    authors = bib.get("author", "Author")
    citation = f'{authors} ({year}). "{title}." <i>{venue}</i>.'

    title_slug = slugify(title)
    permalink = f"/publication/{date}-{title_slug}"

    front_matter = (
        "---\n"
        f'title: "{title}"\n'
        "collection: publications\n"
        "category: manuscripts\n"
        f'permalink: "{permalink}"\n'
        f'excerpt: "{excerpt}"\n'
        f"date: {date}\n"
        f'venue: "{venue}"\n'
        f'slidesurl: "{slidesurl}"\n'
        f'paperurl: "{paperurl}"\n'
        f'bibtexurl: "{bibtexurl}"\n'
        f'citation: "{citation}"\n'
        "---\n"
    )

    md_filename = f"{date}-{title_slug}.md"
    with open(os.path.join(output_dir, md_filename), "w") as f:
        f.write(front_matter)

print(f"Markdown files generated in {output_dir}")
