import csv
import json
import re

def clean_score(value):
    if not value:
        return None
    match = re.search(r'(\d)', value)
    return int(match.group(1)) if match else None

csv_file = 'homepage_ux.csv'
with open(csv_file, mode='r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    data = list(reader)

# Q2 Analysis
q2_col = 'Q2. How did you first  hear about the Tunghai GMBA program?'
q2_counts = {}
for row in data:
    val = row[q2_col]
    q2_counts[val] = q2_counts.get(val, 0) + 1

# Q3 and Q4 Analysis
categories = [
    "Program curriculum and course structure",
    "Tuition fees and scholarship opportunities",
    "Visa and Alien Resident Certificate (ARC) process",
    "Career outcomes and job placement in Taiwan/Asia",
    "Work permit and internship eligibility rules",
    "Housing options near or on campus (Taichung area)",
    "Chinese language support and requirements",
    "Faculty profiles and academic background",
    "Student life, clubs, and international community",
    "Health insurance and medical services"
]

q3_means = []
q4_means = []

for cat in categories:
    q3_vals = [clean_score(row[f'Q3. Importance of each information area [{cat}]']) for row in data]
    q4_vals = [clean_score(row[f'Q4. Sufficiency of information on the current homepage [{cat}]']) for row in data]
    
    q3_mean = sum(filter(None, q3_vals)) / len([v for v in q3_vals if v is not None]) if any(q3_vals) else 0
    q4_mean = sum(filter(None, q4_vals)) / len([v for v in q4_vals if v is not None]) if any(q4_vals) else 0
    
    q3_means.append(round(q3_mean, 2))
    q4_means.append(round(q4_mean, 2))

# Generate HTML
html_template = f"""
<!DOCTYPE html>
<html>
<head>
    <title>GMBA Homepage UX Analysis</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        body {{ font-family: sans-serif; margin: 40px; background-color: #f4f4f9; }}
        .container {{ max-width: 1000px; margin: auto; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        h1 {{ text-align: center; color: #333; }}
        .chart-wrapper {{ margin-bottom: 50px; height: 500px; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>GMBA Homepage UX Analysis</h1>
        
        <div class="chart-wrapper">
            <canvas id="q2Chart"></canvas>
        </div>
        
        <div class="chart-wrapper">
            <canvas id="gapChart"></canvas>
        </div>
    </div>

    <script>
        // Q2 Chart
        const q2Data = {json.dumps(q2_counts)};
        new Chart(document.getElementById('q2Chart'), {{
            type: 'bar',
            data: {{
                labels: Object.keys(q2Data),
                datasets: [{{
                    label: 'How users first heard about the program',
                    data: Object.values(q2Data),
                    backgroundColor: '#4a90e2'
                }}]
            }},
            options: {{
                maintainAspectRatio: false,
                plugins: {{
                    title: {{ display: true, text: 'Information Sources' }}
                }}
            }}
        }});

        // Gap Analysis Chart
        new Chart(document.getElementById('gapChart'), {{
            type: 'bar',
            data: {{
                labels: {json.dumps(categories)},
                datasets: [
                    {{
                        label: 'Importance (Q3)',
                        data: {json.dumps(q3_means)},
                        backgroundColor: 'rgba(74, 144, 226, 0.6)',
                        borderColor: 'rgb(74, 144, 226)',
                        borderWidth: 1
                    }},
                    {{
                        label: 'Sufficiency (Q4)',
                        data: {json.dumps(q4_means)},
                        backgroundColor: 'rgba(231, 76, 60, 0.6)',
                        borderColor: 'rgb(231, 76, 60)',
                        borderWidth: 1
                    }}
                ]
            }},
            options: {{
                maintainAspectRatio: false,
                scales: {{
                    y: {{ beginAtZero: true, max: 5 }}
                }},
                plugins: {{
                    title: {{ display: true, text: 'Importance vs Sufficiency Gap' }}
                }}
            }}
        }});
    </script>
</body>
</html>
"""

with open('viz.html', 'w', encoding='utf-8') as f:
    f.write(html_template)
