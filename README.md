
# FPL19: NumPy Array Analyzer

## Sample 1

Input:
5
10 20 30 40 50

Output:
Maximum: 50
Minimum: 10
Mean: 30.00
Elements at odd indices: [20 40]
Array after adding 5: [15 25 35 45 55]

## Sample 2

Input:
6
-5 0 10 -2 8 4

Output:
Maximum: 10
Minimum: -5
Mean: 2.50
Elements at odd indices: [ 0 -2  4]
Array after adding 5: [ 0  5 15  3 13  9]

## Sample 3

Input:
4
2 4 6 8

Output:
Maximum: 8
Minimum: 2
Mean: 5.00
Elements at odd indices: [4 8]
Array after adding 5: [ 7  9 11 13]




# Question 2: FPL20 - Pandas Filtering and Sorting

## Sample 1: Eligible Students

Input:
4
Ansh 85 90
Rahul 55 80
Aman 70 85
Ravi 90 70

Output:
Name  Marks  Attendance
Ansh  85     90
Aman  70     85
Total Eligible Students: 2

## Sample 2: No Eligible Students

Input:
3
Aman 50 80
Rahul 55 60
Ravi 40 70

Output:
No Eligible Students
Total Eligible Students: 0

## Sample 3: Tied Marks

Input:
4
Ravi 80 90
Aman 80 85
Ansh 90 95
Rahul 80 95

Output:
Name  Marks  Attendance

# Question 3: FPL21 - Missing-Value Cleaning and Group Summary

5
A 10
A NA
B 20
B 30
A 20
Ansh  90     95
Aman  80     85
Rahul 80     95
Ravi  80     90
Total Eligible Students: 4

Missing values filled: 1
Category Averages:
A: 15.00
B: 25.00

4
Fruit 10
Fruit 20
Veg 30
Veg 40

Missing values filled: 0
Category Averages:
Fruit: 15.00
Veg: 35.00

6
B 10
A 20
B NA
A NA
C 30
C 60



# Question 4: FPL22 - Sales Visualization with Matplotlib and Seaborn

## Sample 1: Normal Sales

Input:
4
Jan 100
Feb 200
Mar 150
Apr 300

Output:
Total Sales: 750.00
Highest Sales Label: Apr
Highest Sales Value: 300.00

## Sample 2: Equal Highest Sales

Input:
4
A 100
B 200
C 200
D 150

Output:
Total Sales: 650.00
Highest Sales Label: B
Highest Sales Value: 200.00

## Sample 3: Zero Sales

Input:
3
Pen 0
Book 50
Bag 100

Output:
Total Sales: 150.00
Highest Sales Label: Bag
Highest Sales Value: 100.00

Charts generated using Sample 1.

Missing values filled: 2
Category Averages:
A: 20.00
B: 10.00
C: 45.00


# Question 5: FPL23 - Student Performance Analytics

## Sample 1: Topper Tie

Input:
3
A 80 90 70 90
B 90 80 70 85
C 50 60 70 80

Output:
Student Averages:
A: 80.00
B: 80.00
C: 60.00
Class Average: 73.33
Topper: A
Highest Average: 80.00
Students Passed: 3
Failed Students: None

## Sample 2: Attendance Failure

Input:
3
Riya 80 80 80 74
Aman 60 70 80 90
Neha 30 80 90 95

Output:
Student Averages:
Riya: 80.00
Aman: 70.00
Neha: 66.67
Class Average: 72.22
Topper: Riya
Highest Average: 80.00
Students Passed: 1
Failed Students: Riya, Neha

## Sample 3: All Students Pass

Input:
2
Dev 40 40 40 75
Mia 100 90 80 100

Output:
Student Averages:
Dev: 40.00
Mia: 90.00
Class Average: 65.00



# Question 6: FPL24 - Sales Data Analysis and Category Report

## Sample 1: Repeated Products and Tied Revenue

Input:
5
Pen Stationery 2 10
Book Education 1 30
Pen Stationery 1 10
Book Education 1 0
Pencil Stationery 2 5

Output:
Total Revenue: 70.00
Top Product: Book
Highest Product Revenue: 30.00
Category-wise Revenue:
Education: 30.00
Stationery: 40.00
Files created successfully!

## Sample 2: Normal Sales

Input:
3
Laptop Electronics 2 500
Mouse Electronics 3 20
Chair Furniture 1 100

Output:
Total Revenue: 1160.00
Top Product: Laptop
Highest Product Revenue: 1000.00
Category-wise Revenue:
Electronics: 1060.00
Furniture: 100.00
Files created successfully!

## Sample 3: Zero Revenue

Input:
2
Tea Grocery 5 0
Coffee Grocery 2 0

Output:
Total Revenue: 0.00
Top Product: Coffee
Highest Product Revenue: 0.00
Category-wise Revenue:
Grocery: 0.00
Files created successfully!

Topper: Mia
Highest Average: 90.00
Students Passed: 2
Failed Students: None


