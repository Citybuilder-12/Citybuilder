# Citybuilder

## Pflichten- und Lastenheft

https://app.notion.com/p/Citybuilder-41e668c81092802c99e7f3a6d93b9cc0?source=copy_link

## Entwicklungs-Workflow (Fork-basiert)

- Jede Person forkt das Projekt in ihr eigenes GitHub-Profil.
- Im eigenen Fork: beliebig viele Branches zum Arbeiten parallel an mehreren Features
- Fertiges Feature → Pull Request (PR) aus dem Fork.
- Ziel-Branch: `Citybuilder-12/Citybuilder:main`.

### Fork erstellen
- **Fork** (oben rechts) → Kopie unter eigenem Account (z. B. `st65ph/Citybuilder`).

### Fork klonen & Upstream verbinden
```bash
git clone https://github.com/st65ph/Citybuilder.git
cd Citybuilder
git remote add upstream https://github.com/Citybuilder-12/Citybuilder.git
```

### Feature-Branch anlegen
```bash
git checkout -b feature/mein-feature
```

### Änderungen pushen
```bash
git add .
git commit -m "feat: add map layer toggle"
git push origin feature/mein-feature
```

### Pull Request erstellen
- Fork öffnen → **Contribute** → **Open pull request** → `feature/new-feature` → `Citybuilder-12/Citybuilder:main`.

### Fork mit Upstream synchronisieren
```bash
git fetch upstream
git merge upstream/main   # oder: git rebase upstream/main
git push origin main
```

## Issues

- Jedes Feature und jedes Problem = Issue im Haupt-Repo (`Citybuilder-12/Citybuilder`).
- Vor Start: Issue anlegen, bei Type auswählen um was es ich handelt, potenziell noch Labels setzen
- Titel-Schema: `Kurze Beschreibung` (z. B. `Karten-Layer hinzufügen`).


### Issue-Struktur
```
Beschreibung:
Ziel:
Akzeptanzkriterien:
Hinweise/Kontext: (Notion, Screenshots)
```

## Pull Requests mit Issues verknüpfen

- Fertiges Feature → PR aus privatem Fork über Feature-Branch.
- In PR-Beschreibung: `Fixes #123` (oder `Closes #` / `Resolves #`).
- Issue schließt automatisch bei Merge durch **@HackerBoy110010**.
- Review/Merge durch **@HackerBoy110010**
- Nach dem Merge durch Hackerboy kann die Branch im eigenen Repo gelöscht werden.

## Einheitliche Regeln

**Sprache (Hybrid):** README & Issues = Deutsch; Code-Kommentare, Commits & PR-Titel = Englisch

### Kommunikation
- am besten Diskussionen im Issue/PR
