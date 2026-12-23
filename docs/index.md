---
# The title of the browser tab and of search results; the hero of the page has the
# name of the website as its heading.
title: Open-source apps for Home Assistant, Nextcloud, Paperless-ngx and xTool
description: "Open-source apps by Dennis Otto: HomeDarts for Autodarts in Home Assistant, Paperless-ngx in Nextcloud, Promptline for xTool machines, and tools for GitHub."
# The preview card of shared links, which has room for three lines of title.
social:
  cards_layout_options:
    title: Home Assistant, Nextcloud, Paperless-ngx and xTool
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
  heading: Open-source apps for Home Assistant, Nextcloud, Paperless-ngx and xTool
  lead: "Free projects that connect what you already use at home, in the workshop and on GitHub, each with a guide of its own."
  have: What do you have?
  search: "Looking for one thing? The search at the top finds the pages of every project."
---

<!-- The groups of the projects with their cards come from projects.toml: .github/mkdocs_project.py puts them in place of the marker below while MkDocs builds the website. -->

<!-- projects -->

## What's new { #whats-new }

<!-- The hooks put the latest release of every project, with the headline of its notes, in place of the marker below, and docs/javascripts/projects.js brings it up to date from the data of the dashboard as the page loads. -->

<!-- releases -->

[All releases](releases.md) has the notes of the latest releases of every project, the [dashboard](https://dennis-otto.github.io/repo-blueprint/dashboard/) the state of its checks and the numbers of its tests, and the [feed of all releases](https://dennis-otto.github.io/repo-blueprint/dashboard/releases.atom) brings each new one into a feed reader.

## How they belong together { #together }

<!-- What each project connects, in the words of the page; docs/about.md has the map of all of them as a picture. -->

<ul class="hub-map">
<li><p><span><strong>Autodarts board</strong></span> <span><a href="#homedarts-for-autodarts"><strong>HomeDarts</strong></a></span> <span><strong>Home Assistant</strong></span></p><p>HomeDarts brings the board into Home Assistant, and <a href="#player-switch-for-autodarts">Player Switch</a> changes who plays at its display.</p></li>
<li><p><span><strong>Paperless-ngx</strong></span> <span><a href="#paperless-sync"><strong>Paperless Sync</strong></a></span> <span><strong>Nextcloud</strong></span></p><p>Paperless Sync keeps every document as a file, and <a href="#paperless-unified-search">Paperless Unified Search</a> finds it by the words inside it and opens that file.</p></li>
<li><p><span><strong>Claude Code or Codex</strong></span> <span><a href="#promptline"><strong>Promptline</strong></a></span> <span><strong>xTool Studio</strong></span></p><p>The agent draws, Promptline checks the design and shows it in 3D, and xTool Studio runs the machine.</p></li>
<li><p><span><a href="#repo-blueprint"><strong>Repo Blueprint</strong></a></span> <span><strong>every repository</strong></span> <span><a href="https://dennis-otto.github.io/repo-blueprint/dashboard/"><strong>Dashboard</strong></a></span></p><p>The blueprint makes and updates every repository, the <a href="#issue-assistant">Issue assistant</a> triages its issues, and <a href="#repo-pager">Repo Pager</a> tells when it needs its maintainer.</p></li>
</ul>

The [About page](about.md#together) has the map of all of them, and says who builds them and why.

## Can you trust them? { #trust }

- **The code is open.** Every project is on GitHub under an open-source license, with its tests and its history.
- **You can check a release yourself.** Each one is signed as it is built. The [Trust page](trust.md) has the commands, and the numbers of every project, such as its test coverage and its security score.
- **This website doesn't track you.** It sets no cookie and asks no other server while you read, as its [security page](security.md) says.

## Support

Questions and ideas belong in the repository of each project; vulnerabilities are reported privately, as its security policy describes. If the projects are useful to you, you can support their development.

[:octicons-heart-16: Sponsor](https://github.com/sponsors/Dennis-Otto){ .md-button }
