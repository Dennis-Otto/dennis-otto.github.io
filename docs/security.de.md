---
# The title of the browser tab and of search results; the menu says Diese Website,
# in the section Vertrauen.
title: Sicherheit und Datenschutz
description: "Was die Website unter dennis-otto.github.io in deinem Browser speichert, welche Server eine Seite fragt, wie eine Änderung auf die Website kommt und wo du eine Sicherheitslücke einer der Websites der Adresse meldest."
---

# Sicherheit und Datenschutz

<!-- This page is the German translation of docs/security.md: change both together, and keep every sentence true to the repository and to a measurement of the live website. -->

Diese Seite handelt von der Website unter dennis-otto.github.io selbst: was sie in deinem Browser tut, wie eine Änderung auf sie kommt, wo ihre Vertrauensgrenzen liegen und welche Risiken bleiben. Jedes Projekt beschreibt seine Software auf seiner eigenen Website. [SECURITY.md](https://github.com/Dennis-Otto/dennis-otto.github.io/blob/main/SECURITY.md) erklärt auf Englisch, was mit einer Meldung geschieht und wie das Repository sich selbst schützt.

## Was du erwarten kannst

- **Statische Seiten über HTTPS.** GitHub Pages liefert die Seiten als Dateien aus; kein Code der Website läuft auf einem Server. Eine `http://`-Adresse leitet GitHub Pages auf `https://` um, und es weist deinen Browser an, für diese Adresse ein Jahr lang nur HTTPS zu verwenden (HSTS).
- **Keine Cookies, keine Analyse, keine Werbung, keine Anmeldung** und kein Formular, das deine Eingaben irgendwohin sendet.
- **Schriften und Skripte von dieser Adresse.** Während die Website gebaut wird, lädt das Privacy-Plugin von Material for MkDocs die Schrift Roboto von Google Fonts herunter, und die Website liefert sie selbst aus, unter `/assets/external/`. Wer eine Seite liest, fragt Google nicht. Jedes Diagramm ist ein Bild der Website, also lädt keine Seite ein Skript, das eines zeichnet.
- **Die Suche bleibt in deinem Browser.** Ihr Index ist eine Datei der Website, die auch die Seiten jeder Projekt-Website enthält, und was du ins Suchfeld tippst, verlässt die Seite nicht.
- **Zwei kleine Einträge in deinem Browser.** Sein lokaler Speicher merkt sich, ob die Seiten hell oder dunkel sind (`/.__palette`), und, sobald du bei den Befehlen der Seite [Vertrauen](trust.md) ein Projekt auswählst, welches (`/.__tabs`), damit die Seite seine Befehle wieder zeigt. Keiner von beiden wird irgendwohin gesendet. Die Sprache steckt in der Adresse, `/de/` für Deutsch, und wird nicht gespeichert.
- **Keine Anfrage an einen anderen Server.** Der Link zum Repository in der Kopfzeile wird beim Bau der Website geschrieben; eine Seite zu lesen fragt also keinen Server außer dieser Adresse, und api.github.com wird gar nicht gefragt. Nur ein veralteter Browser ohne `ResizeObserver`, etwa Safari vor Version 13.1, lädt ein kleines Skript von unpkg, das ihn nachrüstet.
- **Links, die die Website verlassen.** Die Buttons der Projekte führen über my.home-assistant.io zum Marketplace deines Home Assistant, zum Nextcloud App Store, zum Chrome Web Store und zu GitHub; dort gelten deren eigene Datenschutzregeln.

GitHub, das die Website hostet, protokolliert die IP-Adresse jedes Besuchers zu Sicherheitszwecken, wie [Informationen zu GitHub Pages](https://docs.github.com/de/pages/getting-started-with-github-pages/about-github-pages#data-collection) beschreibt; dafür gilt die [Allgemeine Datenschutzerklärung von GitHub](https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement).

## Vertrauensgrenzen

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/diagrams/the-trust-boundaries-of-the-website.de.dark.svg">
  <img src="images/diagrams/the-trust-boundaries-of-the-website.de.svg" alt="Die Vertrauensgrenzen der Website: Sechs Grenzen. 1, ein Pull-Request kommt nur über das Regelwerk von main und jede Pflichtprüfung nach main. 2, der Docs-Workflow baut die Website aus main mit Werkzeugen von PyPI, die mit ihren Hashes festgelegt sind, und lädt beim Bauen die Schriften von Google Fonts, jede ebenfalls mit ihrem Hash festgelegt, und die Suchindizes der Projekt-Websites herunter und liest die Notizen der neuesten Releases jedes Projekts von api.github.com, von denen er nur Text, Listen, Überschriften, Tabellen, Code, Zitate und https-Links behält. 3, allein sein Deploy-Job veröffentlicht die Website, in der Umgebung github-pages, die nur main zulässt, mit einem kurzlebigen OIDC-Token. 4, GitHub Pages liefert diese Website an der Wurzel von dennis-otto.github.io aus, im selben Origin wie die Projekt-Websites, die jeweils von ihrem eigenen Repository gebaut und veröffentlicht werden. 5, dein Browser erhält die Seiten über HTTPS, und ein aktueller Browser fragt keinen anderen Server. 6, die Installationslinks führen zum Marketplace von Home Assistant, zum Nextcloud App Store, zum Chrome Web Store und zu GitHub, und jede Person stellt Repo Pager aus einer Kopie seines Repositorys als eigenen Cloudflare Worker bereit.">
</picture>

1. **Ein Pull-Request → `main`.** Eine Änderung kommt nur über einen Pull-Request nach `main`, der auf dem Stand von `main` ist und jede Pflichtprüfung besteht, zusammengefasst zu einem signierten Commit. Das Regelwerk von `main` kennt keine Ausnahmen, auch nicht für Administratoren. Unter den Prüfungen baut *docs* die Website streng, sodass ein Link oder ein Anker, der ins Leere führt, sie scheitern lässt; CodeQL untersucht das Python und das JavaScript der Website und die Workflows, actionlint die Workflows, Gitleaks Geheimnisse und die Abhängigkeitsprüfung neue Abhängigkeiten.
2. **Fremder Code → der Build.** Der Docs-Workflow installiert MkDocs, Material for MkDocs und ihre Plugins von PyPI mit `pip install --require-hashes -r .github/docs-requirements.txt`; pip lehnt also jede Datei ab, deren SHA-256-Hash von der Sperrdatei abweicht. Die Actions sind auf Commit-Hashes festgelegt, und Harden-Runner zeichnet den Netzwerkverkehr jedes Jobs auf. Während die Website gebaut wird, holt sie von anderen Servern:
    - **Die Schriften,** von Google Fonts. Die Hooks des Blueprints legen den SHA-256-Hash jeder einzelnen fest und brechen den Build bei einer Datei ab, die abweicht.
    - **Den Suchindex jeder Projekt-Website** der Adresse, aus dem die Suche dieser Website die Titel und Auszüge bekommt, als reinen Text.
    - **Die Notizen der neuesten Releases jedes Projekts,** von `api.github.com`. Die Hooks behalten davon nur Text, Listen, Überschriften, Tabellen, Code, Zitate und `https`-Links, ohne ein Attribut außer der Adresse eines Links.
    - **Womit jedes Projekt funktioniert,** die Zeile auf seiner Karte, aus der Datei, die `requires` in `projects.toml` nennt, etwa `hacs.json`, `appinfo/info.xml`, `extension/manifest.json` oder `copier.yml`. Die Hooks lesen sie ohne Token von `raw.githubusercontent.com` beim Tag des neuesten Releases und behalten davon nur eine Version.
3. **Der Build → GitHub Pages.** Die Jobs, die die Website bauen, haben ein Token, das nur lesen kann. Allein der Deploy-Job darf veröffentlichen: Er läuft in der Umgebung `github-pages`, die nur Läufe auf `main` zulässt, und weist sich mit einem OIDC-Token aus, das GitHub für genau diesen Lauf ausstellt, statt mit einem gespeicherten Geheimnis. Kein Branch enthält die veröffentlichte Website.
4. **Die Websites der Projekte → dieselbe Adresse.** [HomeDarts for Autodarts](https://dennis-otto.github.io/homedarts-for-autodarts/de/), [Player Switch for Autodarts](https://dennis-otto.github.io/player-switch-for-autodarts/de/), [Paperless Sync](https://dennis-otto.github.io/paperless-sync/de/), [Paperless Unified Search](https://dennis-otto.github.io/paperless-unified-search/de/), [Promptline](https://dennis-otto.github.io/promptline/), der [Issue-Assistent](https://dennis-otto.github.io/issue-assistant/de/), [Repo Pager](https://dennis-otto.github.io/repo-pager/de/) und [Repo Blueprint](https://dennis-otto.github.io/repo-blueprint/de/) liegen in Ordnern der Adresse, und jede wird von ihrem eigenen Repository gebaut und veröffentlicht, mit eigenen Prüfungen. Für deinen Browser sind sie und diese Website ein Origin, `https://dennis-otto.github.io`. Dieses Repository liefert die Wurzel der Adresse aus: `robots.txt`, `security.txt`, `llms.txt` und die Icons für alle, und die 404-Seite für jede Adresse außerhalb der Ordner der Projekte, deren Websites eine fehlende Seite mit ihrer eigenen beantworten.
5. **Die Website → dein Browser.** Die Seiten kommen über HTTPS, und ein aktueller Browser fragt keinen anderen Server.
6. **Die Installationslinks → andere Dienste.** Die SECURITY.md jedes Projekts erklärt, wie du seine Releases prüfst, und jedes kommt von einem eigenen Dienst:
    - **Der Marketplace von Home Assistant,** bis Version 2026.10 HACS, liefert HomeDarts for Autodarts aus und **der Nextcloud App Store** die beiden Paperless-Apps.
    - **Der Chrome Web Store** liefert Player Switch for Autodarts aus, für Chrome, Edge und die anderen Browser auf Basis von Chromium, die die Erweiterung selbst aktuell halten; Firefox lädt sie als temporäres Add-on aus dem Zip eines Releases auf GitHub, weil sie nicht auf addons.mozilla.org gelistet ist.
    - **GitHub** liefert den Issue-Assistenten, Repo Blueprint und die Installer von Promptline für Windows, macOS und Linux aus, das sich aus den Releases seines Repositorys selbst aktuell hält.
    - **Dein eigener Cloudflare Worker** führt Repo Pager aus, der aus keinem Store kommt und auf keinem Server dieser Adresse läuft: Jede Person stellt aus einer Kopie seines Repositorys einen eigenen bereit, mit eigenem Telegram-Bot und eigener GitHub-App, sodass keine Instanz geteilt wird.

## Bedrohungen und Gegenmaßnahmen

- **Ein manipuliertes Build-Werkzeug auf PyPI.** pip installiert nur Dateien mit dem Hash der Sperrdatei. Eine neue Version kommt mit dem Update-Pull-Request des Blueprints und besteht hier jede Prüfung; in repo-blueprint schlägt Renovate sie frühestens eine Woche nach ihrem Erscheinen vor, außer sie schließt eine Sicherheitslücke.

    *Beleg:* `.github/docs-requirements.txt`, die der Blueprint aktuell hält; `stacks/docs/requirements-docs.txt` und `.github/renovate-blueprint.json5` in repo-blueprint

- **Eine veränderte Schrift, heruntergeladen beim Bauen der Website.** Die Hooks des Blueprints legen den SHA-256-Hash jeder Schrift fest und brechen den Build bei einer Datei ab, die abweicht, auch bei einer aus dem Cache des Builds. Der Download läuft über HTTPS auf einem Runner von GitHub, nie in deinem Browser, und Harden-Runner zeichnet ihn auf.

    *Beleg:* `.github/mkdocs-blueprint-pins.toml`, `/assets/external/` der Website, `.github/workflows/docs.yml`

- **Eine schädliche Änderung an einer Seite, einem Hook oder einem Workflow.** Das Regelwerk von `main` ohne Ausnahmen, jede Pflichtprüfung und ein zusammengefasster, signierter Commit.

    *Beleg:* `.github/repository.toml`

- **Eine unbefugte Veröffentlichung.** Allein der Deploy-Job veröffentlicht, in der Umgebung `github-pages`, die nur `main` zulässt, mit einem kurzlebigen OIDC-Token; nirgends ist ein Schlüssel oder Token zum Veröffentlichen gespeichert.

    *Beleg:* `.github/workflows/docs.yml`, die Branch-Regel der Umgebung

- **Eine kompromittierte Abhängigkeit oder Action schickt das Token eines Bots anderswohin.** Die vier Jobs des Catalog-Workflows halten ein Token, das Issues schreibt oder den Docs-Workflow startet, oder das der Release-App; Harden-Runner sperrt darum jeden Host außer denen ihrer Schritte und den Hosts von GitHub, die der Runner selbst braucht, und nimmt sudo und Docker weg, damit kein Schritt die Sperre aufheben kann: GitHub (`api.github.com`, `github.com`), `dennis-otto.github.io`, `raw.githubusercontent.com` und der Speicher der Artefakte für den Vergleich des Katalog-Bots, `api.github.com`, `github.com` und dieser Speicher für seinen Pull-Request, GitHub und `dennis-otto.github.io` für die Wache über die veröffentlichten Websites, allein `api.github.com` für den täglichen Build.

    *Beleg:* `.github/workflows/catalog.yml`, `test_the_bot_reaches_only_github_and_the_address_of_the_websites` und `test_the_rebuild_reaches_only_the_api_of_github` in `tests/test_hub_bot.py`, `test_the_pull_request_of_the_bot_comes_from_a_job_with_the_release_app` in `tests/test_hub_fix.py` und `test_the_watch_reaches_only_github_and_the_address_of_the_websites` in `tests/test_hub_watch.py`

- **Eine Änderung des Katalog-Bots erreicht mehr als den Katalog.** Der Vergleich hält kein Geheimnis und macht seine Änderungen in seiner Kopie des Repositorys. Nur der Job danach hat die Release-App, und nur auf `main`: Er checkt allein sein eigenes Skript aus, vom Commit von `main`, den der Lauf verglichen hat, führt nichts vom Vergleich aus und committet nur `projects.toml`, die READMEs, die Seiten der Website und die Daten der Tests des 404-Skripts, nie einen Workflow. Jede Prüfung läuft auf seinem Pull-Request, und ein Mensch merged ihn.

    *Beleg:* `.github/workflows/catalog.yml`, `scripts/catalog-pull-request.sh`, `test_the_commit_of_the_bot_holds_only_the_files_that_it_edits` in `tests/test_hub_fix.py` und `tests/test_catalog_pull_request.py`, das das Skript gegen ein nachgebildetes gh ausführt

- **Jemand im Netzwerk liest oder verändert eine Seite.** HTTPS, das GitHub Pages erzwingt, und HSTS für ein Jahr.

    *Beleg:* der Header `Strict-Transport-Security: max-age=31556952`

- **Ein Link zu einer anderen Website bricht oder wechselt den Besitzer.** Jede Adresse einer Projektkarte beginnt mit `https://`. Der Links-Workflow prüft jede Woche die Links der Seiten und der README, die jede Adresse der Karten aufführt, und eröffnet ein Issue für einen kaputten. Die Weiterleitung über my.home-assistant.io hinter dem Button zum Marketplace lässt er aus, wie `lychee.toml` festlegt.

    *Beleg:* `URL` in `.github/hub/catalog.py`, `.github/workflows/links.yml`, `lychee.toml`

- **Ein Text aus `projects.toml` zerstört eine Karte oder die strukturierten Daten der Startseite.** Klammern in den Texten einer Karte werden maskiert, und kein Text kann das Skript der strukturierten Daten beenden.

    *Beleg:* `test_a_card_escapes_brackets_in_its_texts` in `tests/test_hub_render.py` und `test_no_text_of_the_catalog_ends_the_script_of_the_structured_data` in `tests/test_hub_address.py`

- **Der Suchindex einer Projekt-Website trägt Markup oder ein Skript in die Suche dieser Website, oder er lässt sich nicht herunterladen.** Die Suche übernimmt von jedem Titel und Auszug eines Projekts nur den reinen Text, maskiert, und lässt einen Index aus, der keiner ist. Ein Projekt, dessen Index sich nicht herunterladen lässt, fehlt bis zum nächsten Build in der Suche, und der Build gelingt trotzdem.

    *Beleg:* `test_an_excerpt_is_the_plain_text_of_a_section`, `test_a_broken_search_index_is_named` und `test_the_search_of_the_address_adds_every_project_website` in `tests/test_hub_search.py`

- **Die Notizen eines Releases tragen Markup oder ein Skript in die Seite Neuigkeiten, oder sie lassen sich nicht lesen.** Der Build übernimmt von den Notizen nur Text, Absätze, Listen, Überschriften, Tabellen, Code, Zitate und Links auf `https://`, ohne ein Attribut außer der Adresse eines Links, und setzt sie erst nach Markdown in die Seite. Ohne die API verlinkt die Seite die Releases auf GitHub, und der Build gelingt trotzdem.

    *Beleg:* `test_no_script_or_picture_of_a_release_reaches_the_page` und `test_the_notes_keep_text_lists_code_and_links_to_https_alone` in `tests/test_hub_releases.py`

- **Eine Datei eines Releases trägt Markup in eine Karte oder die strukturierten Daten, oder sie lässt sich nicht lesen.** Nur ein Wert, auf den `VERSION` passt, also Ziffern, Buchstaben, `.`, `+` und `-`, kommt in die Seite; expat liest das XML ohne externe Entitäten. Lässt sich eine Datei, ein Feld oder ein Release nicht lesen, fehlt die Zeile auf der Karte, und der Build gelingt trotzdem.

    *Beleg:* `test_a_file_without_its_value_is_named` und `test_a_file_that_cant_be_read_leaves_the_line_off_the_card` in `tests/test_hub_requirements.py`

- **Eine kompromittierte Projekt-Website im gemeinsamen Origin.** Nichts zu stehlen: Keine Website der Adresse setzt ein Cookie oder hat eine Anmeldung, und der Speicher des Browsers enthält nur, wie jemand die Seiten sehen will, etwa das Farbschema.

    *Beleg:* die Header und Seiten der laufenden Websites und für diese *The browser keeps only what the security page names* in `tests/e2e/hub.mjs`

## Verbleibende Risiken

- **Die Wurzel der Adresse.** Ein Service Worker, den diese Website registriert, könnte jede Seite von dennis-otto.github.io steuern, die Projekt-Websites eingeschlossen, während eine Projekt-Website einen nur für ihren eigenen Ordner registrieren kann. Diese Website registriert keinen. Deshalb ist eine Änderung an diesem Repository die heikelste von allen.
- **Ein Origin für alle Websites.** Eine Schwachstelle in einer von ihnen, etwa ein Skript, das ein kompromittiertes Build-Werkzeug in ihre Seiten einfügt, erreicht in deinem Browser auch die anderen, denn ein Origin teilt sich den Speicher des Browsers, und eine Seite kann eine andere per Skript steuern.
- **Live-Daten beim Bauen.** Die Suchindizes der Projekt-Websites, die Notizen der Releases und die Stufen von OpenSSF Best Practices ändern sich ohne dieses Repository und können darum keinen festgelegten Hash haben. Die Hooks behalten davon nur reinen Text, wenige HTML-Elemente ohne Attribute und Links auf `https://`-Adressen; schädliche Daten könnten also einen falschen Text zeigen oder zu einer falschen Adresse führen, aber kein Skript ausführen.
- **GitHub.** GitHub hostet die Website und das Repository und protokolliert die IP-Adressen der Besucher. Wer das GitHub-Konto Dennis-Otto kontrolliert, kann jede Website der Adresse ändern.
- **Material for MkDocs.** Material for MkDocs erreicht am 5. Mai 2027 sein Lebensende, wie die [Notizen der Version 9.8.0](https://github.com/squidfunk/mkdocs-material/releases/tag/9.8.0) sagen, mit Fehlerbehebungen für kritische Fehler und Sicherheitsupdates bis zu diesem Tag, die Renovate bringt. Danach bleibt eine Sicherheitslücke in seinem JavaScript womöglich offen, wenn die Website bis dahin nicht zu einem gepflegten Theme gewechselt ist, wie es der [Fahrplan](roadmap.md) plant.

## Eine Sicherheitslücke melden

Bitte eröffne für eine vermutete Sicherheitslücke kein öffentliches Issue. Melde sie vertraulich an das Repository, das die betroffene Website baut; [SECURITY.md](https://github.com/Dennis-Otto/dennis-otto.github.io/blob/main/SECURITY.md#what-happens-next) beschreibt auf Englisch, was danach geschieht und wie schnell. Meldungen auf Deutsch sind willkommen.

| Website | Vertraulich melden |
| --- | --- |
| [Diese Website](index.md), die Wurzel der Adresse und alles, was du nicht zuordnen kannst | [dennis-otto.github.io](https://github.com/Dennis-Otto/dennis-otto.github.io/security/advisories/new) |
| [HomeDarts for Autodarts](https://dennis-otto.github.io/homedarts-for-autodarts/de/) | [homedarts-for-autodarts](https://github.com/Dennis-Otto/homedarts-for-autodarts/security/advisories/new) |
| [Player Switch for Autodarts](https://dennis-otto.github.io/player-switch-for-autodarts/de/) | [player-switch-for-autodarts](https://github.com/Dennis-Otto/player-switch-for-autodarts/security/advisories/new) |
| [Paperless Sync](https://dennis-otto.github.io/paperless-sync/de/) | [paperless-sync](https://github.com/Dennis-Otto/paperless-sync/security/advisories/new) |
| [Paperless Unified Search](https://dennis-otto.github.io/paperless-unified-search/de/) | [paperless-unified-search](https://github.com/Dennis-Otto/paperless-unified-search/security/advisories/new) |
| [Promptline](https://dennis-otto.github.io/promptline/) | [promptline](https://github.com/Dennis-Otto/promptline/security/advisories/new) |
| [Issue-Assistent](https://dennis-otto.github.io/issue-assistant/de/) | [issue-assistant](https://github.com/Dennis-Otto/issue-assistant/security/advisories/new) |
| [Repo Pager](https://dennis-otto.github.io/repo-pager/de/) | [repo-pager](https://github.com/Dennis-Otto/repo-pager/security/advisories/new) |
| [Repo Blueprint](https://dennis-otto.github.io/repo-blueprint/de/) und das [Dashboard](https://dennis-otto.github.io/repo-blueprint/dashboard/) | [repo-blueprint](https://github.com/Dennis-Otto/repo-blueprint/security/advisories/new) |

[security.txt](https://dennis-otto.github.io/security.txt) nennt das erste dieser Formulare für die ganze Adresse und diese Seite als seine Richtlinie.

## Entscheidungen

Die [Entscheidungen](decisions/README.md) erklären auf Englisch, was die Website und ihr Repository prägt, jede mit ihren Gründen.
