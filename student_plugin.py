
import pandas as pd
import json
from semantic_kernel.functions import kernel_function


class StudentPerformancePlugin:
    """
    Plugin for loading and validating student performance data.
    """

    @kernel_function(
        name="load_and_validate_data",
        description="Loads student records from a CSV file and validates the data."
    )
    def load_and_validate_data(self, file_path: str) -> str:
        """
        Loads a CSV dataset and checks its structure and values.
        """

        try:
            # Step 1: Check whether file exists
            import os

            if not os.path.exists(file_path):
                return json.dumps({
                    "status": "error",
                    "message": f"File not found: {file_path}"
                })

            # Step 2: Load CSV dataset
            df = pd.read_csv(file_path)

            # Step 3: Check for empty dataset
            if df.empty:
                return json.dumps({
                    "status": "error",
                    "message": "The dataset is empty."
                })

            # Step 4: Check required columns
            required_columns = [
                "Student_ID",
                "Name",
                "Mathematics",
                "Science",
                "English"
            ]

            missing_columns = [
                col for col in required_columns
                if col not in df.columns
            ]

            if missing_columns:
                return json.dumps({
                    "status": "error",
                    "message": "Required columns are missing.",
                    "missing_columns": missing_columns
                })

            # Step 5: Check missing values
            if df[required_columns].isnull().any().any():
                return json.dumps({
                    "status": "error",
                    "message": "Missing values found in student records."
                })

            # Step 6: Validate marks
            subjects = ["Mathematics", "Science", "English"]

            for subject in subjects:
                df[subject] = pd.to_numeric(
                    df[subject], errors="coerce"
                )

            if df[subjects].isnull().any().any():
                return json.dumps({
                    "status": "error",
                    "message": "Marks must contain valid numeric values."
                })

            if ((df[subjects] < 0) | (df[subjects] > 100)).any().any():
                return json.dumps({
                    "status": "error",
                    "message": "Marks must be between 0 and 100."
                })

            # Step 7: Return validated data
            result = {
                "status": "success",
                "message": "Student dataset loaded and validated successfully.",
                "total_students": len(df),
                "columns": required_columns,
                "data": json.loads(df.to_json(orient="records"))
            }

            return json.dumps(result)

        except Exception as e:
            return json.dumps({
                "status": "error",
                "message": str(e)
            })

    @kernel_function(
        name="calculate_performance",
        description="Calculates total marks, average marks and percentage for each student."
    )
    def calculate_performance(self, input_data: str) -> str:

        try:
            # Step 1: Convert JSON input into Python dictionary
            result = json.loads(input_data)

            # Step 2: Check previous function status
            if result.get("status") != "success":
                return json.dumps({
                    "status": "error",
                    "message": "Cannot calculate performance. Invalid input data."
                })

            # Step 3: Convert student records into DataFrame
            df = pd.DataFrame(result["data"])

            # Step 4: Calculate total marks
            subjects = ["Mathematics", "Science", "English"]

            df["Total"] = df[subjects].sum(axis=1)

            # Step 5: Calculate average marks
            df["Average"] = df["Total"] / len(subjects)

            # Step 6: Calculate percentage
            df["Percentage"] = (df["Total"] / 300) * 100

            # Step 7: Prepare output
            output = {
                "status": "success",
                "message": "Student performance calculated successfully.",
                "total_students": len(df),
                "data": json.loads(
                    df.round(2).to_json(orient="records")
                )
            }

            return json.dumps(output)

        except Exception as e:
            return json.dumps({
                "status": "error",
                "message": str(e)
            })

    @kernel_function(
        name="categorize_students",
        description="Categorizes students based on their average marks."
    )
    def categorize_students(self, input_data: str) -> str:

        try:
            # Step 1: Read input JSON
            result = json.loads(input_data)

            # Step 2: Check input status
            if result.get("status") != "success":
                return json.dumps({
                    "status": "error",
                    "message": "Invalid performance data received."
                })

            # Step 3: Convert data into DataFrame
            df = pd.DataFrame(result["data"])

            # Step 4: Validate Average column
            if "Average" not in df.columns or df.empty:
                return json.dumps({
                    "status": "error",
                    "message": "Average marks are missing or no records exist."
                })

            if df["Average"].isnull().any():
                return json.dumps({
                    "status": "error",
                    "message": "Missing average marks found."
                })

            # Step 5: Categorize students
            def assign_category(avg):

                if avg >= 85:
                    return "Excellent"

                elif avg >= 70:
                    return "Good"

                elif avg >= 50:
                    return "Average"

                else:
                    return "Needs Improvement"

            df["Category"] = df["Average"].apply(assign_category)

            # Step 6: Prepare output
            output = {
                "status": "success",
                "message": "Student categorization completed successfully.",
                "total_students": len(df),
                "data": json.loads(
                    df.round(2).to_json(orient="records")
                )
            }

            return json.dumps(output)

        except Exception as e:
            return json.dumps({
                "status": "error",
                "message": str(e)
            })

    @kernel_function(
        name="generate_performance_report",
        description="Generates a summary report of student performance."
    )
    def generate_performance_report(self, input_data: str) -> str:

        try:
            # Step 1: Read input JSON
            result = json.loads(input_data)

            # Step 2: Validate input status
            if result.get("status") != "success":
                return json.dumps({
                    "status": "error",
                    "message": "Invalid student performance data."
                })

            # Step 3: Convert data into DataFrame
            df = pd.DataFrame(result["data"])

            if df.empty:
                return json.dumps({
                    "status": "error",
                    "message": "No student records available."
                })

            # Step 4: Calculate class statistics
            total_students = len(df)

            class_average = round(df["Percentage"].mean(), 2)

            highest_student = df.loc[
                df["Percentage"].idxmax()
            ]

            lowest_student = df.loc[
                df["Percentage"].idxmin()
            ]

            # Step 5: Count performance categories
            category_counts = (
                df["Category"].value_counts().to_dict()
            )

            # Step 6: Identify students needing improvement
            improvement_students = df[
                df["Category"] == "Needs Improvement"
            ]["Name"].tolist()

            # Step 7: Generate report text
            report = f"""
========================================
       STUDENT PERFORMANCE REPORT
========================================

Total Students: {total_students}

Class Average Percentage: {class_average}%

Highest Performer:
Name: {highest_student['Name']}
Percentage: {highest_student['Percentage']}%

Lowest Performer:
Name: {lowest_student['Name']}
Percentage: {lowest_student['Percentage']}%

PERFORMANCE CATEGORY SUMMARY
----------------------------------------
"""

            for category, count in category_counts.items():
                report += f"{category}: {count} students\n"

            report += """
STUDENTS NEEDING IMPROVEMENT
----------------------------------------
"""

            if improvement_students:
                for name in improvement_students:
                    report += f"- {name}\n"
            else:
                report += "No students require improvement.\n"

            report += "\n========================================\n"

            # Step 8: Save report
            import os

            os.makedirs("outputs", exist_ok=True)

            with open(
                "outputs/student_performance_report.txt",
                "w",
                encoding="utf-8"
            ) as file:
                file.write(report)

            # Step 9: Return result
            output = {
                "status": "success",
                "message": "Performance report generated successfully.",
                "total_students": total_students,
                "class_average": class_average,
                "category_counts": category_counts,
                "report": report,
                "output_file": "outputs/student_performance_report.txt"
            }

            return json.dumps(output)

        except Exception as e:
            return json.dumps({
                "status": "error",
                "message": str(e)
            })
