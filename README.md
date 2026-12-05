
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

