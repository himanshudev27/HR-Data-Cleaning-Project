import pandas as pd
from pathlib import Path
import plotly.graph_objects as go
from plotly.subplots import make_subplots

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / 'data' / 'HR_Analytics_Master.csv')
df['Attrition_Flag'] = pd.to_numeric(df['Attrition_Flag'], errors='coerce').fillna(0).astype(int)
status = df['Employment_Status'].value_counts().rename_axis('Status').reset_index(name='Employees')
reason = df[df['Attrition_Flag'] == 1]['Attrition_Reason'].value_counts().rename_axis('Reason').reset_index(name='Leavers')
department = df.groupby('Department').agg(Employees=('Employee_ID','count'), Leavers=('Attrition_Flag','sum'), Avg_Salary=('Annual_Salary_INR','mean'), Avg_Performance=('Performance_Rating','mean'), Avg_Attendance=('Attendance_Percentage','mean')).reset_index()
department['Cumulative_Attrition_Pct'] = department['Leavers'] / department['Employees'] * 100
status.to_csv(ROOT / 'data' / 'employment_status_summary.csv', index=False)
reason.to_csv(ROOT / 'data' / 'attrition_reason_summary.csv', index=False)
department.to_csv(ROOT / 'data' / 'department_kpi_summary.csv', index=False)
print('Week 3 summary CSV files regenerated.')
