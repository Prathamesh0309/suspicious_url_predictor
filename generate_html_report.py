import markdown
import sys

input_file = "cluster_analysis.md"
output_file = "campaign_analysis_report.html"

try:
    with open(input_file, "r") as f:
        md_text = f.read()

    # Convert markdown to HTML
    html_body = markdown.markdown(md_text, extensions=['extra', 'tables'])

    # Add some nice CSS styling
    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Campaign Clustering Analysis Report</title>
        <style>
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                line-height: 1.6;
                color: #333;
                max-width: 1000px;
                margin: 0 auto;
                padding: 2rem;
                background-color: #f9f9f9;
            }}
            .container {{
                background-color: #fff;
                padding: 2rem 3rem;
                border-radius: 8px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }}
            h1 {{
                color: #2c3e50;
                border-bottom: 2px solid #3498db;
                padding-bottom: 0.5rem;
            }}
            h2 {{
                color: #2980b9;
                margin-top: 2rem;
            }}
            h3 {{
                color: #16a085;
                background-color: #e8f8f5;
                padding: 0.5rem 1rem;
                border-left: 4px solid #1abc9c;
                border-radius: 4px;
            }}
            ul {{
                list-style-type: square;
            }}
            li {{
                margin-bottom: 0.5rem;
                word-break: break-all;
            }}
            strong {{
                color: #2c3e50;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            {html_body}
        </div>
    </body>
    </html>
    """

    with open(output_file, "w") as f:
        f.write(html_content)
        
    print(f"Successfully created {output_file}")
except Exception as e:
    print(f"Error: {e}")
    # Fallback if markdown package is not installed
    print("Markdown package might be missing. Run: pip install markdown")
