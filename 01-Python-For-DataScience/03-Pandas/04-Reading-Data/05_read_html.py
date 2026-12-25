
import pandas as pd
from io import StringIO

# --------------------------------------------------
# 1. Prepare sample HTML content
# --------------------------------------------------

# HTML contains tables that can be read by Pandas.
# We are creating two sample HTML tables.

html_content = """
<html>
<head>
    <title>Employee Information</title>
</head>
<body>

    <h2>Employee Details</h2>

    <table id="employees">
        <tr>
            <th>EmployeeID</th>
            <th>Name</th>
            <th>Department</th>
            <th>Salary</th>
        </tr>
        <tr>
            <td>101</td>
            <td>Amit</td>
            <td>IT</td>
            <td>50000</td>
        </tr>
        <tr>
            <td>102</td>
            <td>Rahul</td>
            <td>HR</td>
            <td>45000</td>
        </tr>
        <tr>
            <td>103</td>
            <td>Priya</td>
            <td>IT</td>
            <td>60000</td>
        </tr>
    </table>

    <h2>Department Information</h2>

    <table id="departments">
        <tr>
            <th>DepartmentID</th>
            <th>DepartmentName</th>
        </tr>
        <tr>
            <td>1</td>
            <td>IT</td>
        </tr>
        <tr>
            <td>2</td>
            <td>HR</td>
        </tr>
    </table>

</body>
</html>
"""

# StringIO allows us to pass HTML text
# as a file-like object to Pandas.

html_file = StringIO(html_content)

# --------------------------------------------------
# 2. Read HTML tables
# --------------------------------------------------

# read_html() searches for HTML table elements
# and converts each table into a DataFrame.
#
# It always returns a list of DataFrames.

tables = pd.read_html(html_file)

print("Number of Tables Found:")
print(len(tables))

# --------------------------------------------------
# 3. Access first HTML table
# --------------------------------------------------

# The first table is available at index 0.

df_employees = tables[0]

print("\nEmployee Table:")
print(df_employees)

# --------------------------------------------------
# 4. Access second HTML table
# --------------------------------------------------

# The second table is available at index 1.

df_departments = tables[1]

print("\nDepartment Table:")
print(df_departments)

# --------------------------------------------------
# 5. Read a table matching specific text
# --------------------------------------------------

# match searches for tables containing the
# specified text.

html_file = StringIO(html_content)

employee_tables = pd.read_html(
    html_file,
    match="EmployeeID"
)

print("\nTables Matching EmployeeID:")
print(employee_tables[0])

# --------------------------------------------------
# 6. Read a table using HTML attributes
# --------------------------------------------------

# attrs allows us to select a table based on
# its HTML attributes.
#
# Here, we select the table with id="employees".

html_file = StringIO(html_content)

employee_tables = pd.read_html(
    html_file,
    attrs={"id": "employees"}
)

print("\nEmployee Table Using HTML ID:")
print(employee_tables[0])
