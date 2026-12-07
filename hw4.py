import math
import sys
from typing import Optional

import build_data
import hw3
from data import CountyDemographics

SUPPORTED_FIELDS = {
    "Education.Bachelor's Degree or Higher",
    "Education.High School or Higher",
    "Ethnicities.American Indian and Alaska Native Alone",
    "Ethnicities.Asian Alone",
    "Ethnicities.Black Alone",
    "Ethnicities.Hispanic or Latino",
    "Ethnicities.Native Hawaiian and Other Pacific Islander Alone",
    "Ethnicities.Two or More Races",
    "Ethnicities.White Alone",
    "Ethnicities.White Alone, not Hispanic or Latino",
    "Income.Persons Below Poverty Level",
}

ARG_COUNTS = {
    "display": 0,
    "filter-state": 1,
    "filter-gt": 2,
    "filter-lt": 2,
    "population-total": 0,
    "population": 1,
    "percent": 1,
}

GREATER = {
    "Education": hw3.education_greater_than,
    "Ethnicities": hw3.ethnicity_greater_than,
    "Income": lambda counties, key, t: hw3.below_poverty_level_greater_than(counties, t),
}
LESS = {
    "Education": hw3.education_less_than,
    "Ethnicities": hw3.ethnicity_less_than,
    "Income": lambda counties, key, t: hw3.below_poverty_level_less_than(counties, t),
}
POPULATION = {
    "Education": hw3.population_by_education,
    "Ethnicities": hw3.population_by_ethnicity,
    "Income": lambda counties, key: hw3.population_below_poverty_level(counties),
}


class OperationError(ValueError):
    """Raised when an operation line is invalid or cannot be computed."""


# Purpose: turn one line of the operations file into an operation.
# Input: a line of text.
# Output: (name, args) with numeric arguments as floats, or None for a blank line.
# Raises OperationError if the line is malformed.
def parse_line(line: str) -> Optional[tuple[str, list]]:
    line = line.strip()
    if line == "":
        return None
    parts = [p.strip() for p in line.split(":")]
    name, args = parts[0], parts[1:]
    if name not in ARG_COUNTS:
        raise OperationError(f"unknown operation '{name}'")
    if len(args) != ARG_COUNTS[name]:
        raise OperationError(
            f"'{name}' expects {ARG_COUNTS[name]} argument(s), got {len(args)}")
    if name == "filter-state":
        if args[0] == "":
            raise OperationError("missing state abbreviation")
    elif name in ("filter-gt", "filter-lt", "population", "percent"):
        if args[0] not in SUPPORTED_FIELDS:
            raise OperationError(f"unsupported field '{args[0]}'")
        if name in ("filter-gt", "filter-lt"):
            try:
                number = float(args[1])
            except ValueError:
                raise OperationError(f"invalid number '{args[1]}'")
            if not math.isfinite(number):
                raise OperationError(f"invalid number '{args[1]}'")
            args[1] = number
    return (name, args)


# Purpose: split "Category.Key" into its two pieces.
# Input: a field name such as "Education.High School or Higher".
# Output: (category, key); only the first '.' splits.
def split_field(field: str) -> tuple[str, str]:
    category, key = field.split(".", 1)
    return (category, key)


# Purpose: keep counties strictly above or below a threshold for a field.
# Inputs: counties, a supported field, a threshold, True for gt / False for lt.
# Output: a NEW list; the input list is not modified.
def filter_by_field(counties: list[CountyDemographics], field: str,
                    threshold: float, greater: bool) -> list[CountyDemographics]:
    category, key = split_field(field)
    table = GREATER if greater else LESS
    return table[category](counties, key, threshold)


# Purpose: estimate how many people fall in a field's category.
# Inputs: counties and a supported field.
# Output: estimated 2014 subpopulation (float).
def estimate_population(counties: list[CountyDemographics], field: str) -> float:
    category, key = split_field(field)
    return POPULATION[category](counties, key)


# Purpose: population-weighted percentage for a field.
# Inputs: counties and a supported field.
# Output: 100 * estimated subpopulation / total population.
# Raises OperationError if the total population is zero.
def percent_of_population(counties: list[CountyDemographics], field: str) -> float:
    total = hw3.population_total(counties)
    if total == 0:
        raise OperationError("total population is zero; percentage is undefined")
    return 100 * estimate_population(counties, field) / total


# Purpose: readable multi-line description of one county.
# Input: a county. Output: a string.
def format_county(county: CountyDemographics) -> str:
    lines = [f"{county.county}, {county.state}",
             f"  Population (2014): {county.population['2014 Population']}"]
    for label, data in (("Education", county.education),
                        ("Ethnicities", county.ethnicities),
                        ("Income", county.income)):
        lines.append(f"  {label}:")
        for key, value in data.items():
            lines.append(f"    {key}: {value}")
    return "\n".join(lines)


# Purpose: run one parsed operation without printing anything.
# Inputs: current counties, operation name, parsed args.
# Output: (new current list, list of output lines).
# Raises OperationError if a computation is undefined.
def execute(counties: list[CountyDemographics], name: str,
            args: list) -> tuple[list[CountyDemographics], list[str]]:
    if name == "display":
        return (counties, [format_county(c) for c in counties])
    if name == "filter-state":
        new = hw3.filter_by_state(counties, args[0])
        return (new, [f"Filter: state == {args[0]} ({len(new)} entries)"])
    if name in ("filter-gt", "filter-lt"):
        new = filter_by_field(counties, args[0], args[1], name == "filter-gt")
        return (new, [f"Filter: {args[0]} {name[-2:]} {args[1]:g} ({len(new)} entries)"])
    if name == "population-total":
        return (counties, [f"2014 population: {hw3.population_total(counties)}"])
    if name == "population":
        value = estimate_population(counties, args[0])
        return (counties, [f"2014 {args[0]} population: {value:.2f}"])
    value = percent_of_population(counties, args[0])
    return (counties, [f"2014 {args[0]} percentage: {value:.2f}"])


# Purpose: run the operations file named on the command line.
# Input: none (reads sys.argv). Output: none (prints results and errors).
def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python hw4.py <operations_file>", file=sys.stderr)
        sys.exit(1)
    path = sys.argv[1]
    try:
        with open(path) as f:
            lines = f.readlines()
    except OSError as e:
        print(f"Error: cannot open '{path}': {e}", file=sys.stderr)
        sys.exit(1)

    counties = build_data.get_data()
    print(f"{len(counties)} entries")
    for number, line in enumerate(lines, start=1):
        try:
            parsed = parse_line(line)
            if parsed is None:
                continue
            counties, output = execute(counties, *parsed)
        except OperationError as e:
            print(f"Error on line {number}: {e}")
            continue
        for text in output:
            print(text)


if __name__ == "__main__":
    main()