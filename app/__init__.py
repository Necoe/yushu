from flask import Flask



def create_app():
    app = Flask(__name__)

    app.config.from_object('config')   # 这里是载入配置文件，不是读取配置文件

    return app