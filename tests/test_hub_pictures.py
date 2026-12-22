"""Tests of .github/hub/pictures.py: the pictures of the cards and the pages from which
the hub draws them.
"""

from __future__ import annotations

import io
import sys
from pathlib import Path

import pytest

import hub.pictures
import hub.reader
from hub_helpers import (
    ROOT,
    catalog_data,
    drawing_data,
    drawn,
    entry,
    hooks,
    repository,
    without_repo,
    write,
)

# A page of the drawn pictures with every placeholder of DRAWING.
TEMPLATE = "${lang}|${name}|${accent}|${screenshot}|${place}"


def test_the_hub_writes_the_page_of_every_picture_that_it_draws(
    tmp_path: Path,
) -> None:
    plain = entry("plain")
    board = without_repo(entry("board", image={"en": "b.png", "de": "de/b.png"}))
    catalog = hub.reader.read(catalog_data(drawn(), plain, board))
    folder = tmp_path / "pages"

    listed = hub.pictures.drawings(catalog, folder, TEMPLATE)

    assert listed == (
        "Dennis-Otto/tool docs/images/projects/tool.webp MIT "
        f"{folder.as_posix()}/tool.en.html "
        "https://raw.githubusercontent.com/Dennis-Otto/tool/HEAD/docs/images/shot.png "
        f"{folder.as_posix()}/tool.en.screenshot.png\n"
        "Dennis-Otto/tool docs/images/projects/de/tool.webp MIT "
        f"{folder.as_posix()}/tool.de.html "
        "https://raw.githubusercontent.com/Dennis-Otto/tool/HEAD/docs/images/de/shot.png "
        f"{folder.as_posix()}/tool.de.screenshot.png\n"
    )
    assert (folder / "tool.en.html").read_text(encoding="utf-8") == (
        "en|The tool|#14b8a6|tool.en.screenshot.png|framed"
    )
    assert (folder / "tool.de.html").read_text(encoding="utf-8") == (
        "de|Das Werkzeug|#14b8a6|tool.de.screenshot.png|framed"
    )
    assert len(list(folder.iterdir())) == 2


def test_the_hub_draws_on_after_a_card_without_a_drawing(tmp_path: Path) -> None:
    # A card with the picture of its social preview in every language, and a project
    # without a card.
    board = entry("board")
    for key in ("group", "image", "alt"):
        del board[key]
    catalog = hub.reader.read(
        catalog_data(entry("plain", second="board"), board, drawn())
    )

    listed = hub.pictures.drawings(catalog, tmp_path / "new" / "pages", "${name}")

    assert [line.split()[1] for line in listed.splitlines()] == [
        "docs/images/projects/tool.webp",
        "docs/images/projects/de/tool.webp",
    ]
    # And the list of the social previews leaves out the project without a card and
    # the one that the hub draws.
    assert [
        line.split()[0] for line in hub.pictures.pictures(catalog).splitlines()
    ] == ["Dennis-Otto/plain"]


def test_the_page_of_a_drawn_picture_escapes_the_name_of_its_project(
    tmp_path: Path,
) -> None:
    name = {"en": "The tool", "de": "Das <Werkzeug> & mehr"}
    catalog = hub.reader.read(catalog_data(drawn(name=name)))

    hub.pictures.drawings(catalog, tmp_path, "${name}")

    assert (tmp_path / "tool.de.html").read_text(encoding="utf-8") == (
        "Das &lt;Werkzeug&gt; &amp; mehr"
    )


def test_a_drawn_picture_hangs_a_screenshot_that_is_larger_without_its_foot(
    tmp_path: Path,
) -> None:
    # Such as the window of an app: from the top of the picture over its bottom edge,
    # larger than inside the margins of a frame.
    catalog = hub.reader.read(catalog_data(drawn(drawing=drawing_data(hangs=True))))

    hub.pictures.drawings(catalog, tmp_path, "${place}")

    assert (tmp_path / "tool.de.html").read_text(encoding="utf-8") == "hanging"


def test_the_script_writes_the_pages_of_the_pictures_that_the_hub_draws(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repository(tmp_path).unlink()
    write(
        tmp_path / hub.pictures.DRAWING,
        (ROOT / hub.pictures.DRAWING).read_text(encoding="utf-8"),
    )
    monkeypatch.chdir(tmp_path)

    assert hooks.main(["--drawings", "pages"], tmp_path) == 0

    lines = capsys.readouterr().out.splitlines()
    # Four of the eight cards have a picture in German too.
    assert len(lines) == 12
    assert [line.split()[:4] for line in lines[-2:]] == [
        [
            "Dennis-Otto/repo-pager",
            "docs/images/projects/de/repo-pager.webp",
            "AGPL-3.0-or-later",
            "pages/repo-pager.de.html",
        ],
        [
            "Dennis-Otto/repo-blueprint",
            "docs/images/projects/repo-blueprint.webp",
            "MIT-0",
            "pages/repo-blueprint.en.html",
        ],
    ]
    pager = (tmp_path / "pages/repo-pager.de.html").read_text(encoding="utf-8")
    assert '<img src="repo-pager.de.screenshot.png" alt="">' in pager


def test_a_card_without_a_repository_has_no_picture_to_make() -> None:
    board = without_repo(entry("board"))

    assert hub.pictures.pictures(hub.reader.read(catalog_data(entry(), board))) == (
        "Dennis-Otto/tool "
        "https://raw.githubusercontent.com/Dennis-Otto/tool/HEAD/.github/social-preview.png"
        " docs/images/projects/tool.webp MIT\n"
    )


def test_the_social_preview_comes_from_the_default_branch_as_the_bot_reads_it() -> None:
    # The catalog bot and the drawings read a repository at HEAD, its default branch,
    # so its social preview comes from there too, never from a branch named main that a
    # repository may lack (#195).
    line = hub.pictures.pictures(hub.reader.read(catalog_data(entry())))

    assert line.split()[1] == hub.web.RAW.format(
        "Dennis-Otto/tool", hub.web.DEFAULT_BRANCH, hub.pictures.SOCIAL_PREVIEW
    )
    assert "/HEAD/" in line.split()[1]


def test_the_script_writes_what_a_console_cannot_show_as_escapes(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repository(tmp_path)
    console = io.TextIOWrapper(io.BytesIO(), encoding="ascii")
    monkeypatch.setattr(sys, "stdout", console)
    monkeypatch.setattr(sys, "stderr", io.StringIO())

    assert hooks.main(["--check"], tmp_path) == 0
    assert console.errors == "backslashreplace"
