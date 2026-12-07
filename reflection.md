# Reflection

## Results

Each result is the percentage of the 2014 population below the poverty level,
computed over the counties that pass the filter. It is population-weighted:
the estimated number of people below poverty (each county's 2014 population
times its poverty percentage / 100) divided by the total 2014 population of
the selected counties. It is not an average of county percentages.

| File | Counties selected | Poverty percentage |
|------|-------------------|--------------------|
| task2_a.ops | High school or higher completion < 80% | 21.10% |
| task2_b.ops | Bachelor's degree or higher completion > 40% | 11.07% |
| task2_c.ops | Hispanic or Latino share > 40% | 19.80% |
| task2_d.ops | Hispanic or Latino share < 40% | 14.75% |

In this data, counties with lower high school completion have a higher
aggregate poverty rate (21.10%) than counties with high bachelor's degree
completion (11.07%). Counties with a Hispanic or Latino share above 40% have a
higher aggregate poverty rate (19.80%) than counties below 40% (14.75%).

## Interpretation

These results describe groups of counties. For example, counties with low high school completion have a poverty rate of 21.10% in aggregate, which says nothing about whether any individual without a diploma is poor. You can't infer individual-level relationships from county-level patterns, as a county average can hide wide variation among its residents, and the same county-level pattern can arise from very different individual-level patterns.

The results also cannot establish causation. Education, ethnicity, and poverty
are tied to other factors, such as local industry, cost of living, urban versus
rural location, and history, so any of these confounders could explain the
differences between the four groups. Selecting counties by one variable and
observing another shows an association only.

## Limitation

The estimates assume each county's percentages apply uniformly to its whole
2014 population, but the percentages come from survey data collected at
different times and with sampling error, and the education percentages may
describe only adults while the weights use total population. The result is
therefore an approximation, not a precise count of people.

## Additional information that would help

Household- or individual-level data (for example, poverty status by education
level within each county) would let us test the individual-level relationship
directly. Cost-of-living or median income by county would also help show
whether poverty differences reflect local conditions.

## Note on empty selections

If a filter had selected no counties, the total population would be zero and
the percentage would be undefined, so I would report it as undefined rather
than as 0%. All four selections here had a nonzero population.