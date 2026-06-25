from pyspark import SparkContext

sc = SparkContext("local[*]", "EmployeeRDD")

# Read CSV
rdd = sc.textFile("data/employees.csv")

header = rdd.first()

employees = (
    rdd.filter(lambda row: row != header)
    .map(lambda row: row.split(","))
    .map(lambda x: (
        int(x[0]),      
        x[1], 
        x[2], 
        int(x[3])
        ))
)

print("\n========== EMPLOYEES SORTED BY SALARY DESC ==========")

sorted_emp = employees.sortBy(lambda x: x[3], ascending=False)

for emp in sorted_emp.collect():
    print(emp)

print("\n========== DEPARTMENT WISE TOTAL SALARY ==========")

dept_salary = (
    employees
    .map(lambda x: (x[2], x[3]))
    .reduceByKey(lambda a, b: a + b)
)

for dept, total in dept_salary.collect():
    print(f"{dept}: {total}")

print("\n========== TOP 3 HIGHEST PAID EMPLOYEES ==========")

top3 = sorted_emp.take(3)

for emp in top3:
    print(emp)

# Save Top 3 Employees
output_rdd = sc.parallelize(
    [f"{emp[0]},{emp[1]},{emp[2]},{emp[3]}" for emp in top3]
)

output_rdd.saveAsTextFile("output/top3_employees")

print("\nTop 3 employees saved successfully!")

sc.stop()