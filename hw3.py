from data import CountyDemographics

POPULATION_KEY = "2014 Population"
POVERTY_KEY = "Persons Below Poverty Level"


def _sub_population(counties: list[CountyDemographics], attribute: str, key: str) -> float:
    total = 0.0
    for county in counties:
        category = getattr(county, attribute)
        if key in category:
            total += county.population[POPULATION_KEY] * category[key] / 100
    return total


def _percent(counties: list[CountyDemographics], attribute: str, key: str) -> float:
    total = population_total(counties)
    if total == 0:
        return 0.0
    return 100 * _sub_population(counties, attribute, key) / total


def _greater_than(counties: list[CountyDemographics], attribute: str, key: str, threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        category = getattr(county, attribute)
        if key in category and category[key] > threshold:
            result.append(county)
    return result


def _less_than(counties: list[CountyDemographics], attribute: str, key: str, threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        category = getattr(county, attribute)
        if key in category and category[key] < threshold:
            result.append(county)
    return result


# Purpose: total the 2014 population of the supplied counties.
# Input: a list of CountyDemographics.
# Output: the sum of every county's "2014 Population" as an int.
def population_total(counties: list[CountyDemographics]) -> int:
    total = 0
    for county in counties:
        total += county.population[POPULATION_KEY]
    return int(total)


# Purpose: select the counties that belong to one state.
# Inputs: a list of counties and a two-letter state abbreviation.
# Output: list of the matching county objects (empty if none match).
def filter_by_state(counties: list[CountyDemographics], state: str) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if county.state == state:
            result.append(county)
    return result


# Purpose: estimate how many people fall in an education category.
# Inputs: a list of counties and an education key.
# Output: total estimated 2014 people (float); 0 if the key does not exist.
def population_by_education(counties: list[CountyDemographics], key: str) -> float:
    return _sub_population(counties, "education", key)


# Purpose: estimate how many people fall in an ethnicity category.
# Inputs: a list of counties and an ethnicities key.
# Output: total estimated 2014 people (float); 0 if the key does not exist.
def population_by_ethnicity(counties: list[CountyDemographics], key: str) -> float:
    return _sub_population(counties, "ethnicities", key)


# Purpose: estimate how many people are below the poverty level.
# Input: a list of counties.
# Output: total estimated 2014 people below poverty level (float).
def population_below_poverty_level(counties: list[CountyDemographics]) -> float:
    return _sub_population(counties, "income", POVERTY_KEY)


# Purpose: overall percentage of the population in an education category.
# Inputs: a list of counties and an education key.
# Output: population-weighted percentage (float); 0 if the key does not
#         exist or the total population is 0.
def percent_by_education(counties: list[CountyDemographics], key: str) -> float:
    return _percent(counties, "education", key)


# Purpose: overall percentage of the population in an ethnicity category.
# Inputs: a list of counties and an ethnicities key.
# Output: population-weighted percentage (float); 0 if the key does not
#         exist or the total population is 0.
def percent_by_ethnicity(counties: list[CountyDemographics], key: str) -> float:
    return _percent(counties, "ethnicities", key)


# Purpose: overall percentage of the population below the poverty level.
# Input: a list of counties.
# Output: population-weighted percentage (float); 0 if total population is 0.
def percent_below_poverty_level(counties: list[CountyDemographics]) -> float:
    return _percent(counties, "income", POVERTY_KEY)


# Purpose: find counties with an education percentage above a threshold.
# Inputs: a list of counties, an education key, and a threshold.
# Output: list of counties where education[key] > threshold.
def education_greater_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    return _greater_than(counties, "education", key, threshold)


# Purpose: find counties with an education percentage below a threshold.
# Inputs: a list of counties, an education key, and a threshold.
# Output: list of counties where education[key] < threshold.
def education_less_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    return _less_than(counties, "education", key, threshold)


# Purpose: find counties with an ethnicity percentage above a threshold.
# Inputs: a list of counties, an ethnicities key, and a threshold.
# Output: list of counties where ethnicities[key] > threshold.
def ethnicity_greater_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    return _greater_than(counties, "ethnicities", key, threshold)


# Purpose: find counties with an ethnicity percentage below a threshold.
# Inputs: a list of counties, an ethnicities key, and a threshold.
# Output: list of counties where ethnicities[key] < threshold.
def ethnicity_less_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    return _less_than(counties, "ethnicities", key, threshold)


# Purpose: find counties whose poverty percentage is above a threshold.
# Inputs: a list of counties and a threshold.
# Output: list of counties where income["Persons Below Poverty Level"] > threshold.
def below_poverty_level_greater_than(counties: list[CountyDemographics], threshold: float) -> list[CountyDemographics]:
    return _greater_than(counties, "income", POVERTY_KEY, threshold)


# Purpose: find counties whose poverty percentage is below a threshold.
# Inputs: a list of counties and a threshold.
# Output: list of counties where income["Persons Below Poverty Level"] < threshold.
def below_poverty_level_less_than(counties: list[CountyDemographics], threshold: float) -> list[CountyDemographics]:
    return _less_than(counties, "income", POVERTY_KEY, threshold)