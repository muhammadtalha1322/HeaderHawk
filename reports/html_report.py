from datetime import datetime


def generate_html_report(data, score_data, filename="report.html"):
    html = f"""
    <html>
    <head>
        <title>HeaderHawk Report</title>
        <style>
            body {{ font-family: Arial; background: #111; color: #eee; }}
            .box {{ padding: 10px; margin: 10px; border: 1px solid #444; }}
            .high {{ color: red; }}
            .medium {{ color: orange; }}
            .low {{ color: green; }}
        </style>
    </head>
    <body>
        <h1>HeaderHawk Security Report</h1>
        <div class="box">
            <p><b>URL:</b> {data.get('url')}</p>
            <p><b>IP:</b> {data.get('ip')}</p>
            <p><b>Server:</b> {data.get('server')}</p>
            <p><b>Score:</b> {score_data['score']}</p>
            <p><b>Grade:</b> {score_data['grade']}</p>
        </div>

        <div class="box">
            <h3>Issues</h3>
            <ul>
                {''.join([f"<li>{i}</li>" for i in score_data['issues']])}
            </ul>
        </div>

        <footer>
            Generated at {datetime.now()}
        </footer>
    </body>
    </html>
    """

    with open(filename, "w") as f:
        f.write(html)

    return filename
