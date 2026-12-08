# Remote Calendar Participants

Variante de l'intégration `remote_calendar` de Home Assistant (2026.12.0, licence Apache 2.0).
Elle ajoute à la description de chaque événement la ligne `Participants : ...`
issue des champs `ATTENDEE` du flux iCal.

Modifications : domaine, manifest, traductions, `calendar.py`, `const.py`.

## Installation
1. HACS > Dépôts personnalisés > ajouter ce dépôt (catégorie Intégration).
2. Télécharger puis redémarrer Home Assistant.
3. Ajouter l'intégration « Remote Calendar Participants » avec le lien de flux.

Ne jamais enregistrer le lien de flux dans ce dépôt.

## Suivi de la version officielle
Une GitHub Action hebdomadaire ouvre une pull request à chaque nouvelle version stable.
Activer : Settings > Actions > General > « Allow GitHub Actions to create and approve pull requests ».
Un échec signale que le code ou les messages officiels ont changé : adaptation manuelle.

## Alerte sur le téléphone en cas d'échec
1. Créer une automatisation avec `homeassistant/automation_alerte.yaml` et un identifiant de webhook long et aléatoire.
2. Secret GitHub `HA_WEBHOOK_URL` : `https://<adresse externe HA>/api/webhook/<identifiant>`.
3. Actions > lancer le workflow en cochant la simulation d'échec.

Ne jamais enregistrer l'identifiant réel dans ce dépôt.
