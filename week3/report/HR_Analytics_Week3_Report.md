# HR Analytics & Workforce Insights
## Week 3: Data Visualization & Reporting
**Prepared by:** Himanshu Raj · **Date:** 4 December 2026

> **Data note:** This project uses 600 synthetic employee records. Attrition outcomes and reasons are simulated and do not describe a real employer.

## 1. Executive summary
The dashboard turns workforce statistics into six accessible visual views. The dataset represents 600 employees, with 90 simulated leavers and a cumulative leaver share of 15.0%. Employment status consists of 486 Active, 24 On Leave and 90 Resigned records. Average annual salary is ₹60,381; average performance rating is 3.20/5; average attendance is 91.7%.

## 2. Metric definitions
- Employees represented: count of employee records.
- Leavers: records where Attrition_Flag = 1.
- Cumulative leaver share: leavers divided by all records (15.0%). This is not an annualized attrition rate.
- Average salary: mean Annual_Salary_INR.
- Average attendance: mean Attendance_Percentage.
- Performance rating: average rating on the dataset's 1–5 scale.

## 3. Visual design rationale
KPI cards establish context first. Bar charts are used for categorical comparisons because they make department and reason differences easy to compare. Chart titles state the subject, axes state units, and labels support readers who do not regularly interpret data charts. The interactive dashboard uses Plotly and opens in a browser.

## 4. Insights from visualizations
### Employment status
486 records are Active, 24 are On Leave and 90 are Resigned. This provides a simple status snapshot of the synthetic cohort.

### Cumulative leaver share by department
The highest percentage in the supplied department summary is Unknown (22.2%), based on only 18 records; Human Resources is 17.6% and Engineering 17.3%. The Unknown category should first be investigated as a data-quality issue. Small groups can produce unstable percentages.

### Recorded leaver reasons
Higher Studies appears 18 times, Relocation 16, Work-Life Balance 16, Career Growth 15, Personal Reasons 14 and Compensation 11. These are simulated reason labels, not verified employee feedback.

### Salary
Engineering has the highest department average (₹84,645), while Human Resources has the lowest (₹46,825). Department averages can reflect job mix, seniority and location; they are not proof of unfair pay. A deeper review should compare role, experience and location, including medians.

### Attendance
Department averages range from approximately 90.6% to 93.2%. Attendance alone is not a measure of engagement or productivity; leave policy, role requirements and work arrangements should be considered.

### Performance
The average rating is 3.20/5. Rating counts are: 1 = 30, 2 = 87, 3 = 262, 4 = 173 and 5 = 48. Most records carry a rating of 3 or 4. Ratings should be interpreted alongside role expectations and review-process consistency.

## 5. Recommendations
1. Treat department-level leaver shares as prompts for further questions, not as labels of poor management.
2. Validate exit reasons using genuine, consistently coded feedback before planning retention actions.
3. Compare compensation by role, experience and location using median as well as average salary.
4. Interpret attendance with leave approvals, shifts and work arrangements.
5. Review performance ratings alongside role-specific goals and manager calibration.
6. For real HR use, apply privacy controls and never make individual employment decisions solely from dashboard indicators.

## 6. Limitations and responsible use
All employee records and attrition outcomes are synthetic. The leaver share is cumulative, not annualized. Descriptive patterns do not establish causation. This dataset must not be used for hiring, promotion, pay, attendance enforcement, performance management or termination decisions.

## 7. Tools
Python, Pandas, Matplotlib and Plotly were used for summaries, charts and the interactive dashboard. CSV summaries are provided for reuse in Tableau Public.

## 8. Conclusion
The dashboard demonstrates how HR metrics can be presented in a clear sequence for non-technical stakeholders. Real-world adoption would require validated HRIS data, agreed metric definitions, privacy safeguards and review by HR specialists.
