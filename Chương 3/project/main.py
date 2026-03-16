from flask import Flask
from flask import render_template
from matplotlib.pyplot import title

app = Flask(__name__)
@app.route('/')
def load_data():
    import pandas as pd
    df = pd.read_csv('gradedata.csv')
    html_table = df.iloc[:5].to_html(classes='data', escape=False)
    return html_table
@app.route('/loadPage04')
def Introduction():
    html_table = load_data();
    return render_template('Page_04_Table.html', tables=html_table, titles=html_table.columns.values)
if __name__ == '__main__':
    app.run(debug=True)