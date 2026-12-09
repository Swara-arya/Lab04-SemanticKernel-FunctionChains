# Learning Reflection
## Lab 04 – Semantic Kernel Service Wrapper with Function Chains

**Student Name:** Swara Arya  
**Course:** B.Sc. Data Science – Third Year  
**Project:** Automated Student Performance Analysis

### 1. Why did you select this particular application?

I selected Automated Student Performance Analysis because I wanted to develop a practical data science application related to the academic environment. Student performance analysis is an important task in educational institutions, and analysing student marks manually can become time-consuming when dealing with multiple records.

Through this project, I wanted to understand how Python and Microsoft Semantic Kernel can be used to automate data processing and generate meaningful analytical results.

### 2. What is the role of Semantic Kernel in your application?

Microsoft Semantic Kernel acts as the orchestration framework in my application. It allows me to register my native Python functions as a plugin and execute them through a structured workflow.

It manages the execution of different functions and helps transfer the output of one function to another. I implemented Semantic Kernel locally without requiring any paid AI service or commercial API key.

### 3. What functions did you develop, and how are they connected?

I developed four reusable native Python functions under the StudentPerformancePlugin:

1. **Load and Validate Data:** Loads the student CSV dataset and checks for missing or invalid records.
2. **Calculate Performance:** Calculates the average marks and percentage of each student.
3. **Categorize Students:** Assigns performance categories such as Excellent, Good, Average and Needs Improvement.
4. **Generate Performance Report:** Calculates class statistics, identifies the highest and lowest performers, and generates a final report.

These functions are connected sequentially. The output of the first function becomes the input of the second, and this process continues until the final report is generated.

### 4. How does the service wrapper manage function execution?

I created a separate `service_wrapper.py` file containing the `StudentPerformanceService` class.

The service wrapper initializes the Semantic Kernel instance, registers the student performance plugin and manages the execution of all four functions.

It also transfers data between functions, checks their execution status and returns the final report. This makes the application more organized, modular and reusable.

### 5. How does function chaining improve data processing and automation?

Function chaining allows multiple operations to execute automatically in a predefined sequence.

Instead of calling each function manually, the application executes the complete workflow through the service wrapper.

It reduces repetitive manual work, improves code organization and makes the data processing workflow easier to maintain. Each function performs a specific task, making the application modular and reusable.

### 6. What challenges did you encounter, and how did you resolve them?

During development, I encountered a few challenges:

- Understanding how to initialize Semantic Kernel and register native Python functions as plugins.
- Understanding how data is transferred between sequential functions.
- Managing asynchronous function execution using Python's `async` and `await`.
- Handling incorrect file paths while testing different datasets.
- Implementing validation for missing values and marks outside the valid range.

I resolved these challenges by testing individual functions separately, checking error messages, correcting file paths and gradually integrating all functions into the service wrapper.

Working through these issues helped me improve my debugging and problem-solving skills.

### 7. How would you extend your application to solve a more complex data science problem?

In the future, I would like to extend this application by including additional student information such as attendance, assignment scores and internal assessment marks.

I could also integrate data visualization to display student performance through charts and dashboards.

Another possible enhancement would be to integrate a machine learning model to identify students who may be at academic risk based on their previous performance.

These improvements could transform the current application into a more comprehensive student performance analysis system.

---

## Conclusion

This lab helped me understand the practical implementation of Microsoft Semantic Kernel, native Python functions, plugins, function chaining and service wrappers.

Developing the Automated Student Performance Analysis application gave me hands-on experience in building an automated data science workflow.

It also improved my understanding of modular programming, data processing, error handling and project management using GitHub.