from flask import Flask
import json
import logging

# Set environment variables


app = Flask(__name__)



# Set the logging level
app.logger.setLevel(logging.ERROR)

# Disable logging to the console
log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)




# Set the template folder
app.template_folder = 'pages'
app.static_folder = 'static'


@app.route('/example')
def example():
    data = {
        "message": "This is an example response",
        "data": {
            "key1": "value1",
            "key2": "value2"
        }
    }
    return json.dumps(data), 200, {'Content-Type': 'application/json'}


if __name__ == '__main__':
    app.run(debug=True)