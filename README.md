
# Student Grade Tracker

## Project Description

Student Grade Tracker is a Python command-line
application that reads student grades from a CSV
file and generates a class performance report.

The application calculates student averages,
assigns letter grades, and creates a text report.

## Features

- Read student data from a CSV file
- Calculate individual student averages
- Handle missing grade values
- Assign letter grades (A, B, C, D, F)
- Calculate class average
- Find highest and lowest averages
- Show grade distribution
- Display top 5 students
- Generate grade_report.txt
- Handle missing CSV files

## Project Structure

Module-Project-Student-Grade-Tracker/
    grade_tracker.py
    README.md
    requirements.txt
    grade_report.txt
    data/
        students.csv

## Requirements

Python 3.9 or newer.

No external Python libraries are required.

## How to Run

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Open the terminal in the project root.
4. Run:

    python grade_tracker.py

## Expected Results

The program should load 15 students.

Class average: 79.4
Highest average: 95.2
Lowest average: 58.2

Grade Distribution:

A: 3
B: 4
C: 5
D: 2
F: 1

The report will be saved to:

grade_report.txt

## Error Handling

If students.csv is missing, the application
displays a helpful error message.

Make sure the CSV file is located at:

data/students.csv

Missing grades are skipped during calculations.

Students without valid grades receive N/A.

## Python Concepts Used

- Variables
- Lists
- Dictionaries
- Functions
- Loops
- Conditional statements
- Exception handling
- File input/output
- CSV processing

## Author

Student project for Coding Temple.
