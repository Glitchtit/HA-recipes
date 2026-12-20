"""Service descriptions given to Assist must not offer actions Assist lacks.

Uses stdlib only: no homeassistant, no PyYAML in the test venv.
"""
import ast
import json
import pathlib
import re

_COMPONENT = (
    pathlib.Path(__file__).resolve().parents[1]
    / "custom_components"
    / "ha_recipes"
)


def _llm_actions():
    """Read the module-level ACTIONS tuple from llm.py without importing it."""
    tree = ast.parse((_COMPONENT / "llm.py").read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "ACTIONS" for t in node.targets
        ):
            return ast.literal_eval(node.value)
    raise AssertionError("no module-level ACTIONS assignment in llm.py")


def _services_yaml_blocks():
    """Split services.yaml into top-level blocks at `^([a-z_]+):` lines."""
    blocks = {}
    current = None
    for line in (_COMPONENT / "services.yaml").read_text(encoding="utf-8").splitlines():
        match = re.match(r"^([a-z_]+):\s*$", line)
        if match:
            current = match.group(1)
            blocks[current] = []
        elif current is not None:
            blocks[current].append(line)
    return {name: "\n".join(lines) for name, lines in blocks.items()}


def _service_descriptions_from_json(path):
    data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    return {
        name: service["description"] for name, service in data["services"].items()
    }


def _offered_but_unavailable(text, allowed, others):
    """Return a mentioned action name not in `allowed`, or None."""
    for name in re.findall(r"ha_recipes(?:\.|__)([a-z_]+)", text):
        if name not in allowed:
            return name
    for name in others:
        if re.search(r"\b%s\b" % name, text):
            return name
    return None


def test_services_yaml_has_a_block_for_every_llm_action():
    blocks = _services_yaml_blocks()
    for action in _llm_actions():
        assert action in blocks, "services.yaml has no %s block" % action


def test_services_yaml_descriptions_of_llm_actions_do_not_offer_other_actions():
    blocks = _services_yaml_blocks()
    allowed = set(_llm_actions())
    others = set(blocks) - allowed
    for action in sorted(allowed):
        offered = _offered_but_unavailable(blocks[action], allowed, others)
        assert offered is None, "services.yaml %s mentions %s" % (action, offered)


def test_strings_json_descriptions_of_llm_actions_do_not_offer_other_actions():
    descriptions = _service_descriptions_from_json(_COMPONENT / "strings.json")
    allowed = set(_llm_actions())
    others = set(descriptions) - allowed
    for action in sorted(allowed):
        offered = _offered_but_unavailable(descriptions[action], allowed, others)
        assert offered is None, "strings.json %s mentions %s" % (action, offered)


def test_en_json_descriptions_of_llm_actions_do_not_offer_other_actions():
    descriptions = _service_descriptions_from_json(
        _COMPONENT / "translations" / "en.json"
    )
    allowed = set(_llm_actions())
    others = set(descriptions) - allowed
    for action in sorted(allowed):
        offered = _offered_but_unavailable(descriptions[action], allowed, others)
        assert offered is None, "en.json %s mentions %s" % (action, offered)


def test_strings_json_and_en_json_search_descriptions_match():
    def search_description(name):
        return _service_descriptions_from_json(_COMPONENT / name)["search"]

    assert search_description("strings.json") == search_description(
        "translations/en.json"
    )