"""Check the participant line without installing Home Assistant."""

import ast
import pathlib

from ical.event import Event
from ical.types import CalAddress

path = pathlib.Path(__file__).resolve().parent.parent / (
    "custom_components/remote_calendar_participants/calendar.py"
)
source = path.read_text()
wanted = {"_participant_name", "_description_with_participants"}
code = "\n".join(
    ast.get_source_segment(source, node)
    for node in ast.parse(source).body
    if isinstance(node, ast.FunctionDef) and node.name in wanted
)
ns = {"Event": Event, "CalAddress": CalAddress}
exec(code, ns)
event = Event(
    summary="test",
    start="2026-01-01",
    end="2026-01-02",
    attendees=[CalAddress(uri="mailto:a@example.org", common_name="A"), CalAddress(uri="B")],
)
assert ns["_description_with_participants"](event) == "Participants : A, B"
print("OK")
