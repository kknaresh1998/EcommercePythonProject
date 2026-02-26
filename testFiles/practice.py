# r = lambda q : q*2
# s = lambda q : q*3
# x = 2
# x = r(x) #= 4
# x = s(x) #= 12
# x = r(x) #= 24
# print(x)
import json

import pytest

from testFiles.conftest import browserInstance

# integer, float, string, dictionary and boolean

# what are the operators in python?
#The main types of operators in Python include:
    #
    # Arithmetic Operators: Used for mathematical calculations like addition (+), subtraction (-), multiplication (*), division (/), modulus (%), floor division (//), and exponentiation (**).
    # Assignment Operators: Used to assign values to variables. They can combine an arithmetic operation with assignment, such as += (add and assign) or -= (subtract and assign). This category also includes bitwise assignment operators.
    # Comparison Operators: Compare two values and return a Boolean result (True or False). Examples include == (equal to), != (not equal to), > (greater than), and < (less than).
    # Logical Operators: Combine conditional statements and return a Boolean result. These are and, or, and not.
    # Identity Operators: Compare the memory locations of two objects to see if they are the same. The operators are is and is not.
    # Membership Operators: Check if a value is present in a sequence. The operators are in and not in.
    # Bitwise Operators: Work on the binary representations of integers. These include & (AND), | (OR), ^ (XOR), ~ (NOT), << (left shift), and >> (right shift).

#
# # Python file handling operations?
#
# with open("File path","w") as f
#     f.write("hnvfvx") -- it will create if not exist
# with open("File path","r") as r
#     content = r.read()
#     print(content) -- it will through an error if not exist
# with open("File path","c") as c
#     c.write("hnvfvx") -- it will create if not exist


#print(2 + 3)

# for num in range(2,5,1):
#     print(num, end=",")
#
# s = "ABCD"
# b = s + "EF"
# print(s)

# data_file_path = '../ file Path'
# with open(data_file_path) as f:
#     data_file = json.load(f)
#     data_list = data_file["data"]  #data:{}
#
# @pytest.mark.parametrize("data_list_item", data_list)
# def teat_function(browserInstance, data_list_item):
#     signin.sdnvjnvd(data_list_item["username"], data_list_item["password"])
# #
#
# Json file should be like
# {
#     data:[
#         {
#
#         },
#         {
#
#         }
#     ]
# }

#   pytest -n 10 // pytest-xdist plugin you need to run in parallel.

#  Review of all command line options into one single command and run the Framework
# pytest -n 2 -m smoke --html=Reports/reports.html --self-contained-html -v -s --browser_name=firefox
#
# Breakdown of the Command
# Each part of the command serves a specific purpose for test execution and reporting:
#
#     pytest: The base command to invoke the pytest testing framework.
#     -n 2: Runs tests in parallel using 2 worker nodes. This requires the pytest-xdist plugin.
#     -m smoke: Only runs tests marked with @pytest.mark.smoke. This is used to filter for specific test suites like "smoke" tests.
#     --html=Reports/reports.html: Generates a visual HTML report at the specified path. This requires the pytest-html plugin.
#     --self-contained-html: Bundles CSS and other assets into the single HTML file for easier sharing.
#     -v: Enables verbose mode, providing more detailed output in the terminal.
#     -s: Disables console output capturing, allowing you to see print statements directly during execution.
#     --browser_name=firefox: A custom command-line argument. This is not a default pytest flag; it must be defined in your project's conftest.py file using the pytest_addoption hook to pass the browser choice to your tests.

# 🎯 2️⃣ What They Actually Ask
#
# They ask conceptual + practical questions like:
#
# 🔹 Reporting Questions
#
# How do you generate HTML reports in pytest?
#
# Which plugin do you use?
#
# How do you attach screenshots to failed tests?
#
# How do you customize reports?
#
# Expected Answer:
#
# We use pytest-html plugin.
# On failure, we capture screenshots using Selenium’s save_screenshot() inside pytest_runtest_makereport hook and attach it to the report.
#
# That’s enough. They don’t need exact code.
#
# 🔹 Hooks Questions
#
# They might ask:
#
# What are pytest hooks?
#
# Have you used conftest.py?
#
# How do you perform actions after test execution?
#
# Expected Answer:
#
# Yes, I use pytest_runtest_makereport hook to capture screenshots on failure and attach them to HTML report.
#
# That’s professional-level answer.
#
# 🎯 3️⃣ When Would They Ask Detailed Hook Code?
#
# Only if:
#
# You’re interviewing for SDET-II / Senior Automation Engineer
#
# You claim you built framework from scratch
#
# Company is very framework-focused
#
# Even then, they won’t expect exact syntax.
# They’ll check understanding.
#
# 🎯 4️⃣ What Is MORE Important for Interview?
#
# These matter more:
#
# ✔ Page Object Model
# ✔ Fixture usage
# ✔ Parametrization
# ✔ Data-driven testing
# ✔ Parallel execution (xdist)
# ✔ CI/CD integration
# ✔ Framework folder structure
# ✔ Exception handling
# ✔ Logging
#
# Hooks are bonus knowledge.
#
# 🏆 Best Interview Answer (Memorize This)
#
# If asked:
#
# "How do you capture screenshots in your framework?"
#
# Say:
#
# I use pytest-html plugin for reporting.
# I implemented screenshot capturing inside pytest_runtest_makereport hook in conftest.py.
# Whenever a test fails, the driver instance is fetched from the fixture, and a screenshot is saved and attached to the HTML report.
#
# That sounds senior-level 👌
