"""The pictures of the cards: the pages from which scripts/project-pictures.sh draws
one for each language that has its own, with a screenshot of the repository of its
project, and the list of those that it makes from the social preview of a repository,
for a project without a screenshot to draw.
"""

from __future__ import annotations

from html import escape
from pathlib import Path, PurePosixPath
from string import Template

from . import web
from .catalog import Catalog

# The page from which scripts/project-pictures.sh draws the picture of a card, a
# screenshot of the repository of its project in the light of its accent.
DRAWING = ".github/card-picture.html"
# The social preview of a repository, which is the picture of the card of a project
# without a drawing.
SOCIAL_PREVIEW = ".github/social-preview.png"


def pictures(catalog: Catalog) -> str:
    """The pictures of the cards that come from the social preview of a repository,
    those of the projects without a drawing, one per line for
    scripts/project-pictures.sh: the repository, the address of its social preview on
    its default branch, which the catalog bot and the drawings read there too, the
    file in the repository that the picture goes to, and the license of the
    repository, which is that of the picture too."""
    return "".join(
        f"{project.repo} "
        f"{web.RAW.format(project.repo, web.DEFAULT_BRANCH, SOCIAL_PREVIEW)} "
        f"docs/{project.picture.src[catalog.default]} {project.license}\n"
        for project in catalog.projects
        if project.repo is not None
        and project.picture is not None
        and project.picture.drawing is None
    )


def drawings(catalog: Catalog, folder: Path, template: str) -> str:
    """Write into folder the page of every picture that the hub draws, from template,
    the page of DRAWING, and list each, one per line for scripts/project-pictures.sh:
    the repository, the file in the repository that the picture goes to, the license
    of the repository, the page, and the address and the file in folder of its
    screenshot.

    The page names the file by its name alone, since it is beside it, and says how
    the screenshot stands: hanging from the top for a drawing that hangs, and framed
    otherwise."""
    lines = []
    folder.mkdir(parents=True, exist_ok=True)
    for project in catalog.projects:
        image = project.picture
        if project.repo is None or image is None or image.drawing is None:
            continue
        for language, screenshot in image.drawing.screenshot.items():
            base = f"{project.slug}.{language}"
            shot = f"{base}.screenshot{PurePosixPath(screenshot).suffix}"
            page = folder / f"{base}.html"
            page.write_text(
                Template(template).substitute(
                    lang=escape(language),
                    name=escape(project.name[language]),
                    accent=image.drawing.accent,
                    screenshot=escape(shot),
                    place="hanging" if image.drawing.hangs else "framed",
                ),
                encoding="utf-8",
                newline="\n",
            )
            fields = [
                project.repo,
                f"docs/{image.src[language]}",
                str(project.license),
                page.as_posix(),
                web.RAW.format(project.repo, web.DEFAULT_BRANCH, screenshot),
                (folder / shot).as_posix(),
            ]
            lines.append(" ".join(fields) + "\n")
    return "".join(lines)
