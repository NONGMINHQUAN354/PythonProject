from flask import Flask, request, render_template

app: Flask = Flask(__name__, static_url_path='/static')
app.template_folder = 'templates'
app.static_folder= 'static'
#Mặc định gọi form search
@app.route('/')
def index():
    return render_template(
        'Search.html', search_text="")

#Đối với phương thức Search
@app.route('/search', methods=['POST'])
def search():
    #Get data from Request
    search_text = request.form['searchInput']
    return render_template('Search.html',
                           search_text=search_text,
                           table=None)

if __name__ == '__main__':
    app.run(debug=True)