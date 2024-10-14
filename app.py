from flask import Flask, request, jsonify, make_response
application = Flask(__name__)





class ResponseHandler:


    @staticmethod
    def method_not_allowed():
        return make_response("Method Not Allowed", 405)


    @staticmethod
    def bad_request():
        return make_response("Bad Request", 400)


    @staticmethod
    def json_message(message_text, status_code=200):
        return jsonify({"message": message_text}), status_code







@application.route('/hello', methods=['GET', 'POST'])
def handle_hello():
    if request.method == 'GET':
        return ResponseHandler.json_message("world")
    else:
        return ResponseHandler.method_not_allowed()






@application.route('/hello/<username>', methods=['GET', 'POST'])
def handle_hello_user(username):
    if request.method == 'POST':
        greeting = f"Hi, {username}."
        return ResponseHandler.json_message(greeting)
    else:
        return ResponseHandler.method_not_allowed()





@application.route('/test', methods=['GET', 'POST'])
def handle_test():
    if request.method == 'GET':
        return ResponseHandler.json_message("test is successful")
    elif request.method == 'POST':
        msg_value = request.args.get('msg')
        if msg_value:
            return ResponseHandler.json_message(msg_value)
        else:
            return ResponseHandler.bad_request()
    else:
        return ResponseHandler.method_not_allowed()



if __name__ == '__main__':
    application.run(host='0.0.0.0', port=8090)
