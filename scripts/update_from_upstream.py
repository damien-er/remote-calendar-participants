#!/usr/bin/env python3
"""Rebuild the custom integration from an upstream Home Assistant checkout.

Usage: update_from_upstream.py <core_checkout> <version>
Fails loudly if a patched line or the upstream strings have changed.
"""

import json
import pathlib
import shutil
import sys

D = "remote_calendar_participants"
core, version = pathlib.Path(sys.argv[1]), sys.argv[2]
src = core / "homeassistant/components/remote_calendar"
root = pathlib.Path(__file__).resolve().parent.parent
dst = root / "custom_components" / D
snapshot = root / "scripts/upstream_strings.json"

# New or removed messages need a manual update of translations/
strings = json.loads((src / "strings.json").read_text())
if strings != json.loads(snapshot.read_text()):
    sys.exit("ECHEC : strings.json officiel modifie, adapter les traductions "
             "puis mettre a jour scripts/upstream_strings.json")

for old in dst.glob("*.py"):
    old.unlink()
for f in src.glob("*.py"):
    shutil.copy(f, dst / f.name)


def sub(name, before, after):
    path = dst / name
    text = path.read_text()
    if text.count(before) != 1:
        sys.exit(f"ECHEC : point de modification introuvable dans {name} : {before!r}")
    path.write_text(text.replace(before, after))


sub('const.py','DOMAIN = "remote_calendar"',f'DOMAIN = "{D}"')
sub('calendar.py','        description=event.description,\n','        description=_description_with_participants(event),\n')
sub('calendar.py','def _get_calendar_event(event: Event)','''def _participant_name(attendee: CalAddress) -> str:
    """Return the display name of an attendee: CN, else the address."""
    if attendee.common_name:
        return attendee.common_name
    return str(attendee.uri).removeprefix("mailto:")


def _description_with_participants(event: Event) -> str | None:
    """Append the attendee list to the event description."""
    if not event.attendees:
        return event.description
    names = ", ".join(_participant_name(attendee) for attendee in event.attendees)
    line = f"Participants : {names}"
    return f"{event.description}\\n{line}" if event.description else line


def _get_calendar_event(event: Event)''')
sub('calendar.py','from ical.timeline import Timeline, materialize_timeline\n','from ical.timeline import Timeline, materialize_timeline\nfrom ical.types import CalAddress\n')

upstream = json.loads((src / "manifest.json").read_text())
manifest_path = dst / "manifest.json"
manifest = json.loads(manifest_path.read_text())
manifest["requirements"] = upstream["requirements"]
manifest["version"] = version
manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")

hacs_path = root / "hacs.json"
hacs = json.loads(hacs_path.read_text())
hacs["homeassistant"] = version
hacs_path.write_text(json.dumps(hacs, indent=2) + "\n")
(root / "UPSTREAM_VERSION").write_text(version + "\n")
