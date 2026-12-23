---
# The title of the browser tab and of search results; the hero of the page has the
# name of the website as its heading.
title: Open-Source-Apps für Home Assistant, Nextcloud, Paperless-ngx und xTool
description: "Open-Source-Apps von Dennis Otto: HomeDarts for Autodarts in Home Assistant, Paperless-ngx in Nextcloud, Promptline für xTool und Werkzeuge für GitHub."
# The preview card of shared links, which has room for three lines of title.
social:
  cards_layout_options:
    title: Home Assistant, Nextcloud, Paperless-ngx und xTool
# A landing page: the hero of overrides/home.html instead of the heading and the
# pencil of a page of documentation, neither menu nor footer with a next page, and no
# path above the hero, which overrides/partials/path.html leaves out.
template: home.html
hide:
  - navigation
  - toc
  - footer
  - path
hero:
  heading: Open-Source-Apps für Home Assistant, Nextcloud, Paperless-ngx und xTool
  lead: "Kostenlose Projekte, die verbinden, was du zu Hause, in der Werkstatt und auf GitHub schon nutzt, jedes mit einer eigenen Anleitung."
  have: Was hast du?
  search: "Suchst du etwas Bestimmtes? Die Suche oben findet die Seiten aller Projekte."
---

<!-- The groups of the projects with their cards come from projects.toml: .github/mkdocs_project.py puts them in place of the marker below while MkDocs builds the website. -->

<!-- projects -->

## Neuigkeiten { #whats-new }

<!-- The hooks put the latest release of every project, with the headline of its notes, in place of the marker below, and docs/javascripts/projects.js brings it up to date from the data of the dashboard as the page loads. -->

<!-- releases -->

[Alle Releases](releases.md) hat die Notizen der letzten Releases jedes Projekts, das [Dashboard](https://dennis-otto.github.io/repo-blueprint/dashboard/) den Stand seiner Prüfungen und die Zahlen seiner Tests, und der [Feed aller Releases](https://dennis-otto.github.io/repo-blueprint/dashboard/releases.atom) bringt jedes neue in einen Feedreader.

## Wie sie zusammengehören { #together }

<!-- What each project connects, in the words of the page; docs/about.de.md has the map of all of them as a picture. -->

<ul class="hub-map">
<li><p><span><strong>Autodarts-Board</strong></span> <span><a href="#homedarts-for-autodarts"><strong>HomeDarts</strong></a></span> <span><strong>Home Assistant</strong></span></p><p>HomeDarts bringt das Board in Home Assistant, und <a href="#player-switch-for-autodarts">Player Switch</a> wechselt, wer an seinem Display spielt.</p></li>
<li><p><span><strong>Paperless-ngx</strong></span> <span><a href="#paperless-sync"><strong>Paperless Sync</strong></a></span> <span><strong>Nextcloud</strong></span></p><p>Paperless Sync legt jedes Dokument als Datei ab, und <a href="#paperless-unified-search">Paperless Unified Search</a> findet es an den Wörtern, die darin stehen, und öffnet genau diese Datei.</p></li>
<li><p><span><strong>Claude Code oder Codex</strong></span> <span><a href="#promptline"><strong>Promptline</strong></a></span> <span><strong>xTool Studio</strong></span></p><p>Der Agent zeichnet, Promptline prüft das Design und zeigt es in 3D, und xTool Studio steuert die Maschine.</p></li>
<li><p><span><a href="#repo-blueprint"><strong>Repo Blueprint</strong></a></span> <span><strong>jedes Repository</strong></span> <span><a href="https://dennis-otto.github.io/repo-blueprint/dashboard/"><strong>Dashboard</strong></a></span></p><p>Der Blueprint macht und aktualisiert jedes Repository, der <a href="#issue-assistant">Issue-Assistent</a> sichtet seine Issues, und <a href="#repo-pager">Repo Pager</a> meldet, wenn es seinen Maintainer braucht.</p></li>
</ul>

Die Seite [Über](about.md#together) hat die Karte aller Projekte und sagt, wer sie baut und warum.

## Kannst du ihnen vertrauen? { #trust }

- **Der Code ist offen.** Jedes Projekt liegt unter einer Open-Source-Lizenz auf GitHub, mit seinen Tests und seinem Verlauf.
- **Du kannst ein Release selbst prüfen.** Jedes wird beim Bauen signiert. Die Seite [Vertrauen](trust.md) hat die Befehle dafür und die Zahlen jedes Projekts, etwa seine Testabdeckung und seinen Sicherheitswert.
- **Diese Website verfolgt dich nicht.** Sie setzt kein Cookie und fragt beim Lesen keinen anderen Server, wie ihre [Sicherheitsseite](security.md) sagt.

## Unterstützung

Fragen und Ideen gehören ins Repository des jeweiligen Projekts; Sicherheitslücken werden vertraulich gemeldet, wie es dessen Sicherheitsrichtlinie beschreibt. Wenn dir die Projekte nützen, kannst du ihre Entwicklung unterstützen.

[:octicons-heart-16: Unterstützen](https://github.com/sponsors/Dennis-Otto){ .md-button }
