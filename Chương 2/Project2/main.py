from flask import Flask
from flask import render_template
app = Flask(__name__)
@app.route('/loadPage02')
def loadPage02():
    lst = [['alpha', 'alpha.html'],
           ['beta', 'beta.html'],
           ['gamma', 'gamma.html'],]
    return render_template('Page_02_For Menu.html',
                           seq=lst);
if __name__ == '__main__':
    app.run(debug=True)