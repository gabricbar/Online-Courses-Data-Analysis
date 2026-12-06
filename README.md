# Online Courses Data Analysis

First-semester academic project for Fundamentals of Programming (Fundamentos de Programación), University of Seville, 2022–2023.

## Overview

A Python program for exploring course-level data from an online learning platform. The original academic dataset covered HarvardX and MITx courses and contained nine columns describing course launch dates, subjects, honor-code certificates, participation, forum activity and gender percentages.

## Features

- CSV parsing into named tuples, with date, boolean and numeric conversions.
- Filtering courses by institution and participation criteria.
- Grouping courses by launch year and counting subject categories.
- Summarising participation and ranking forum activity.
- Plotting institution-level participation and sorted gender percentages with Matplotlib.

## Structure

- `src/cursos.py`: original analysis functions.
- `src/test_cursos.py`: original interactive demonstration script (not automated unit tests).
- `data/courses_2(2).csv`: synthetic sample data with the original schema.
- `requirements.txt`: external dependency.

## Running the project

With Python 3 installed, run the following from the repository root:

```bash
python -m pip install -r requirements.txt
python src/test_cursos.py
```

Enter `3` when prompted for the number of forum-activity values per year. Other demonstrations are available by enabling the corresponding calls at the bottom of `src/test_cursos.py`.

## Data and limitations

The included sample has 30 synthetic records; it is not a source of real HarvardX/MITx statistics. The original course dataset is omitted pending verification of its redistribution terms. The original implementation is retained in Spanish. This is an introductory academic exercise, not a validated analytics package. Some aggregation and percentage calculations require correction (including selecting the institution with the maximum participation and aggregating repeated course titles). The demonstration script is not a comprehensive test suite.
