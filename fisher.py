from app import create_app


app = create_app()


if __name__ == '__main__':
    # 生产环境 nginx + uwsgi

    app.run(host='0.0.0.0', debug=app.config['DEBUG'])  # 读取配置参数像访问字典一样配置参数






















    # config 就是 dict 的一个子类
    # app.add_url_rule('/hello',view_func=hello)

    # status code 200,404,301
    # content-type http headers 告知解析方式
    # content-type = text/html
    # 封装为Response对象，视图函数永远返回response对象
    # headers = {
    #     'content-type': 'text/plain',
    #     'location': 'http://www.bing.com'
    # }
    # response = make_response('<html></html>')
    # response.headers = headers
