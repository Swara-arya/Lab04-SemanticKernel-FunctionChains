
import json

from semantic_kernel import Kernel
from semantic_kernel.functions import KernelArguments

from plugins.student_plugin import StudentPerformancePlugin


class StudentPerformanceService:

    def __init__(self):

        # Initialize Semantic Kernel
        self.kernel = Kernel()

        # Create plugin instance
        self.student_plugin = StudentPerformancePlugin()

        # Register plugin
        self.kernel.add_plugin(
            plugin=self.student_plugin,
            plugin_name="StudentPerformance"
        )

        print("Student Performance Service initialized!")

    async def execute_function(self, function_name, **kwargs):
        """
        Executes an individual Semantic Kernel function.
        """

        result = await self.kernel.invoke(
            plugin_name="StudentPerformance",
            function_name=function_name,
            arguments=KernelArguments(**kwargs)
        )

        return str(result.value)

    async def analyze_students(self, file_path):
        """
        Executes the complete student performance workflow.
        """

        print("\nStarting Student Performance Analysis...")
        print("=" * 50)

        # FUNCTION 1: Load and validate data
        print("\nExecuting Function 1...")

        result1 = await self.execute_function(
            "load_and_validate_data",
            file_path=file_path
        )

        output1 = json.loads(result1)
        print(output1["message"])

        if output1["status"] != "success":
            return output1

        # FUNCTION 2: Calculate performance
        print("\nExecuting Function 2...")

        result2 = await self.execute_function(
            "calculate_performance",
            input_data=result1
        )

        output2 = json.loads(result2)
        print(output2["message"])

        if output2["status"] != "success":
            return output2

        # FUNCTION 3: Categorize students
        print("\nExecuting Function 3...")

        result3 = await self.execute_function(
            "categorize_students",
            input_data=result2
        )

        output3 = json.loads(result3)
        print(output3["message"])

        if output3["status"] != "success":
            return output3

        # FUNCTION 4: Generate report
        print("\nExecuting Function 4...")

        result4 = await self.execute_function(
            "generate_performance_report",
            input_data=result3
        )

        output4 = json.loads(result4)
        print(output4["message"])

        if output4["status"] != "success":
            return output4

        print("\nAll functions executed successfully!")

        return output4
