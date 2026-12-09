# Automated Student Performance Analysis
### Lab 04 – Building a Semantic Kernel Service Wrapper with Function Chains

**Student Name:** Swara Arya  
**Registration Number:** 24215226 
**Course:** B.Sc. Data Science  and AI
**Year:** Third Year  

---

## 1. Project Overview

Automated Student Performance Analysis is a Python-based data science application developed using Microsoft Semantic Kernel and Pandas.

The project automates the process of analysing student academic performance through a sequence of reusable Python functions.

Instead of performing every analytical task manually, the application uses Semantic Kernel to coordinate multiple functions and execute them in a sequential workflow.

The application loads student records, validates the dataset, calculates student performance, assigns performance categories and generates a final performance report.

## 2. Problem Statement

Educational institutions often need to analyse student academic performance to identify high-performing students and students who may require additional academic support.

Performing these tasks manually can be time-consuming, especially when working with multiple student records.

This project aims to automate student performance analysis through a structured function chain using Microsoft Semantic Kernel.

## 3. Project Objectives

- Understand the fundamentals of Microsoft Semantic Kernel.
- Develop reusable native Python functions.
- Register Python functions as Semantic Kernel plugins.
- Implement sequential function chaining.
- Automate student performance calculations.
- Categorize students according to their academic performance.
- Generate an automated performance report.
- Implement input validation and error handling.
- Develop a reusable service wrapper.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Microsoft Semantic Kernel | Function orchestration |
| Pandas | Dataset processing and analysis |
| VS Code | Development environment |
| Git and GitHub | Version control and project submission |

All processing is performed locally. No paid AI subscription or commercial API key is required.

## 5. Dataset Description

The project uses a CSV dataset containing student academic records.

**Dataset columns:**

- Student_ID
- Name
- Mathematics
- Science
- English

Each record represents an individual student and contains their marks in three subjects.

The application uses these marks to calculate averages and percentages.

## 6. Function Chain Architecture

The application consists of four sequential functions registered under the `StudentPerformancePlugin`.

### Function 1: Load and Validate Data
- Reads the student CSV dataset.
- Checks whether the file exists.
- Validates the required columns and student records.
- Handles missing or invalid marks.

### Function 2: Calculate Performance
- Receives validated student records.
- Calculates average marks.
- Calculates student percentages.
- Returns the processed student data.

### Function 3: Categorize Students
Students are classified according to their average marks.

| Average Marks | Category |
|---|---|
| 85–100 | Excellent |
| 70–84.99 | Good |
| 50–69.99 | Average |
| Below 50 | Needs Improvement |

### Function 4: Generate Performance Report
- Calculates the overall class average.
- Identifies the highest-performing student.
- Identifies the lowest-performing student.
- Counts students in each performance category.
- Identifies students needing improvement.
- Saves the final report as a text file.

## 7. Function Chain Workflow

The functions are executed sequentially.

```text
Student CSV Dataset
        |
        v
Function 1
Load and Validate Data
        |
        v
Function 2
Calculate Performance
        |
        v
Function 3
Categorize Students
        |
        v
Function 4
Generate Performance Report
        |
        v
Final Report
```

The output of each function becomes the input of the next function.

## 8. Service Wrapper

The project includes a separate `service_wrapper.py` file.

It contains the `StudentPerformanceService` class, which manages the complete execution workflow.

Its responsibilities include:

- Initializing the Semantic Kernel instance.
- Registering the StudentPerformancePlugin.
- Executing individual functions.
- Passing output data between functions.
- Managing sequential execution.
- Handling unsuccessful function results.
- Returning the final performance report.

The main application calls the service wrapper instead of executing all functions individually.

## 9. Project Structure

```text
Lab04-SemanticKernel-FunctionChains/
│
├── data/
│   ├── students.csv
│   ├── test_students.csv
│   ├── invalid_marks.csv
│   └── missing_values.csv
│
├── outputs/
│   └── student