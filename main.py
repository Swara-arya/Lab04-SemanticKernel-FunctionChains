
import asyncio

from service_wrapper import StudentPerformanceService


async def main():

    print("========================================")
    print(" AUTOMATED STUDENT PERFORMANCE ANALYSIS")
    print("========================================")

    # Initialize service wrapper
    service = StudentPerformanceService()

    # Execute complete workflow
    result = await service.analyze_students(
        file_path="data/missing_values.csv"
    )

    # Display final report
    if result["status"] == "success":

        print("\nFINAL PERFORMANCE REPORT")
        print("=" * 50)

        print(result["report"])

        print("\nReport saved successfully!")
        print(result["output_file"])

    else:
        print("\nWorkflow failed!")
        print(result["message"])


if __name__ == "__main__":
    asyncio.run(main())
