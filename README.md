# Citybuilder

## Pflichten- und Lastenheft

[https://app.notion.com/p/Citybuilder-41e668c81092802c99e7f3a6d93b9cc0?source=copy_link](https://app.notion.com/p/Citybuilder-41e668c81092802c99e7f3a6d93b9cc0?source=copy_link)

## Entwicklungs-Workflow

- Jede Person arbeitet direkt im Haupt-Repo `Citybuilder-12/Citybuilder`.
- Jede Person erstellt **einen eigenen Branch**
- Fertiges Feature → Pull Request (PR) aus dem eigenen Branch nach `main`.
- Ziel-Branch: `Citybuilder-12/Citybuilder:main`.

### Repository klonen
```bash
git clone https://github.com/Citybuilder-12/Citybuilder.git
cd Citybuilder
```

### Eigenen Branch anlegen
```bash
git checkout -b st65ph
git push -u origin st65ph
```
Kann alternativ auch über die Webseite angelegt werden.

### Änderungen pushen
```bash
git add .
git commit -m "feat: add map layer toggle"
git push origin st65ph
```

### Pull Request erstellen
- Eigenen Branch öffnen → **Contribute** → **Open pull request** → `st65ph` → `Citybuilder-12/Citybuilder:main`.

### Branch mit main synchronisieren
```bash
git fetch origin
git merge main   # oder: git rebase main
git push origin st65ph
```

## Issues

- Jedes Feature und jedes Problem = Issue im Haupt-Repo (`Citybuilder-12/Citybuilder`)
- Vor Start: Issue anlegen, bei **Type** auswählen, um was es sich handelt, potenziell noch Labels setzen
- Titel-Schema: `Kurze Beschreibung` (z. B. `Karten-Layer hinzufügen`)

### Issue-Struktur
```
Beschreibung:
Ziel:
Akzeptanzkriterien:
Hinweise/Kontext: (Notion, Screenshots)
```

## Pull Requests mit Issues verknüpfen

- Fertiges Feature → PR über den eigenen Branch
- In PR-Beschreibung: `Fixes #123` (oder `Closes #` / `Resolves #`)
- Issue schließt automatisch bei Merge durch **@HackerBoy110010**

## Einheitliche Regeln

**Sprache (Hybrid):** README & Issues = Deutsch; Code-Kommentare, Commits & PR-Titel = Englisch

### Kommunikation
- Am besten Diskussionen im Issue/PR.
