"""Validate clause links first, then run the actual Behave scenarios."""

import argparse
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

from behave.configuration import Configuration
from behave.model import ScenarioOutline
from behave.parser import ParserError, parse_file
from behave.runner import Runner

ROOT = Path(__file__).resolve().parents[1]
CLAUSE = re.compile(r"([A-Z]+[1-9][0-9]*)\.\s+(\S.*)")


def contract(path):
    clauses = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        match = CLAUSE.fullmatch(line)
        if not match:
            if re.match(r"^\s*[A-Z]+\d+\b", line):
                raise ValueError(
                    f"{path}:{number}: expected ID, period and promise, e.g. P1. ..."
                )
            continue
        key, promise = match.groups()
        if key in clauses:
            raise ValueError(f"{path}:{number}: duplicate clause {key}")
        clauses[key] = promise
    return clauses


def links(scenario, clauses):
    ids = [
        tag.removeprefix("covers_")
        for tag in scenario.tags
        if tag.startswith("covers_")
    ]
    where = f"{scenario.location} ({scenario.name})"
    if not ids:
        raise ValueError(f"{where}: missing scenario tag, e.g. @covers_P1")
    if len(set(ids)) != len(ids):
        raise ValueError(f"{where}: duplicate clause tag")
    unknown = set(ids) - clauses.keys()
    if unknown:
        raise ValueError(f"{where}: unknown clause {sorted(unknown)}")
    kinds = [step.step_type for step in scenario.all_steps]
    if not re.fullmatch(r"(given)+when(then)+", "".join(kinds)):
        raise ValueError(f"{where}: use a Given, one When and at least one Then")
    return ids


def preflight(paths, clauses):
    count = 0
    for path in paths:
        feature = parse_file(str(path))
        if not feature or not feature.walk_scenarios():
            raise ValueError(f"{path}: add a scenario or example rows")
        for scenario in feature.walk_scenarios(with_outlines=True):
            if isinstance(scenario, ScenarioOutline):
                if not scenario.scenarios:
                    raise ValueError(f"{scenario.location}: empty outline")
                continue
            links(scenario, clauses)
            count += 1
    return count


def report_failure(scenario):
    print(f"{scenario.location}  {scenario.name}")
    if scenario.error_message:
        print(scenario.error_message)
    for step in scenario.all_steps:
        if step.status.name in {"passed", "skipped", "untested"}:
            continue
        print(f"  {step.status.name.upper()}  {step.keyword} {step.name}")
        if step.error_message:
            print(step.error_message)


def check(strict):
    clauses = contract(Path("docs/behavior.md"))
    paths = sorted(Path("specs").rglob("*.feature"))
    expected = preflight(paths, clauses)
    failed = False
    report = defaultdict(list)
    observed = 0
    if expected:
        config = Configuration(
            ["--no-summary", "--no-color", "--format=progress", "specs"],
            load_config=False,
        )
        runner = Runner(config)
        failed = runner.run()
        for feature in runner.features:
            for scenario in feature.walk_scenarios():
                observed += 1
                status = scenario.status.name.upper()
                if status != "PASSED":
                    failed = True
                    report_failure(scenario)
                for key in links(scenario, clauses):
                    report[key].append(
                        f"{status}  {scenario.location}  {scenario.name}"
                    )
    if observed != expected:
        print(f"Expected {expected} scenarios but saw {observed}.", file=sys.stderr)
        failed = True
    for key, promise in clauses.items():
        print(f"{key}  {promise}")
        for result in report[key] or ["NONE  No linked example"]:
            print(f"  {result}")
    missing = [key for key in clauses if not report[key]]
    print(f"{len(clauses)} clauses, {observed} scenarios, {len(missing)} unlinked")
    if not clauses:
        print(
            "No product contract yet. Start with docs/product.md and docs/behavior.md."
        )
    if strict and (not expected or missing):
        print(
            "Strict mode requires examples for every clause and at least one scenario."
        )
        failed = True
    return int(failed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--strict", action="store_true", help="fail on empty or unlinked behavior"
    )
    parser.add_argument(
        "--example", action="store_true", help="run the isolated Echo example"
    )
    options = parser.parse_args()
    root = ROOT / "examples/echo" if options.example else ROOT
    os.chdir(root)
    sys.path.insert(0, str(root))
    print("Echo tutorial" if options.example else "Product", flush=True)
    if not __debug__:
        parser.error("Assertions are disabled. Run Python without -O.")
    try:
        return check(options.strict)
    except (ValueError, OSError, ParserError) as exc:
        print(f"Invalid specification: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
