from flask import Flask

app = Flask(__name__)


@app.route('/')
def home():
    return f"Bosh sahifaga xush kelibsiz"


@app.route('/hello')
def hello():
    return f"Salom foydalanuvchi"

@app.route('/bye')
def bye():
    return f"Xayr, yana keling!"


if __name__ == '__main__':
    app.run(debug=True)



#2-misol
from flask import Flask

app = Flask(__name__)

@app.route('/name')
def show_name():
    return f"Ismim Kamal"


@app.route('/age')
def show_age():
    return f"Yoshim 25 da"


@app.route('/city')
def show_city():
    return f"Toshkentda yashayman"


#3-misol
from flask import Flask

app = Flask(__name__)

@app.route('/school')
def school():
    return f"Men universitetda o'qiyman"
