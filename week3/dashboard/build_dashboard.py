import pandas as pd
from pathlib import Path
import plotly.graph_objects as go
from plotly.subplots import make_subplots

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
status = pd.read_csv(DATA / 'employment_status_summary.csv')
reason = pd.read_csv(DATA / 'attrition_reason_summary.csv')
department = pd.read_csv(DATA / 'department_kpi_summary.csv')
headcount = int(status['Employees'].sum())
leavers = int(reason['Leavers'].sum())
share = 100 * leavers / headcount if headcount else 0
fig = make_subplots(rows=3, cols=2, specs=[[{'type':'indicator'},{'type':'indicator'}],[{'type':'bar'},{'type':'bar'}],[{'type':'bar'},{'type':'bar'}]], subplot_titles=('Employees represented','Cumulative leaver share','Employment status','Recorded leaver reasons','Average salary by department (INR)','Average attendance by department (%)'))
fig.add_trace(go.Indicator(mode='number', value=headcount), row=1, col=1)
fig.add_trace(go.Indicator(mode='number', value=share, number={'suffix':'%','valueformat':'.1f'}), row=1, col=2)
fig.add_trace(go.Bar(x=status['Status'], y=status['Employees']), row=2, col=1)
fig.add_trace(go.Bar(x=reason['Reason'], y=reason['Leavers']), row=2, col=2)
fig.add_trace(go.Bar(x=department['Department'], y=department['Avg_Salary']), row=3, col=1)
fig.add_trace(go.Bar(x=department['Department'], y=department['Avg_Attendance']), row=3, col=2)
fig.update_layout(title='HR Analytics & Workforce Insights', template='plotly_white', height=1100, width=1400, showlegend=False)
fig.write_html(ROOT / 'dashboard' / 'HR_Analytics_Interactive_Dashboard.html', include_plotlyjs='cdn')
print('Dashboard regenerated from the committed summary CSV files.')
