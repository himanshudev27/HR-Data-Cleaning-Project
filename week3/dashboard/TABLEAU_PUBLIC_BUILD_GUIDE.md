# Tableau Public Build Guide

1. Open Tableau Public and connect to the HR master CSV in the parent project.
2. Create a dashboard titled **HR Analytics & Workforce Insights**.
3. KPI cards: COUNTD(Employee_ID), SUM(Attrition_Flag), AVG(Annual_Salary_INR), AVG(Performance_Rating), AVG(Attendance_Percentage).
4. Build sheets for: HR Overview, Attrition, Salary, Performance and Attendance.
5. Attrition by department: SUM(Attrition_Flag)/COUNT(Employee_ID), formatted as percentage and explicitly labelled **cumulative leaver share (not annualized)**.
6. Salary: compare average and median by department and Job_Role.
7. Performance: employee count by Performance_Rating, split by department if useful.
8. Attendance: average Attendance_Percentage and Leave_Days by department.
9. Add filters for Department, Location, Gender and Age_Group.
10. Use descriptive chart titles, axis labels, legends and a footer: "Synthetic portfolio dataset; not real employee data."
