import tornado.ioloop
import tornado.web
import json
import logging
from Services.util import Util


logging.basicConfig(level=logging.INFO)


class RegisterHandler(tornado.web.RequestHandler):

    def set_default_headers(self):
        self.set_header("Access-Control-Allow-Origin", "*")
        self.set_header("Access-Control-Allow-Headers", "Content-Type")
        self.set_header("Access-Control-Allow-Methods", "POST, OPTIONS")

    def options(self):
        self.set_status(204)
        self.finish()

    def post(self):
        logger = logging.getLogger(__name__)
        logger.info("ENTERED REGISTER HANDLER")

        try:
            data = json.loads(self.request.body)

            if not data.get("email"):
                self.set_status(400)
                self.write({"error": "Email is required"})
                return

            util = Util()
            result = util.register_user(data)

            self.write(result)

        except Exception as e:
            logger.error(f"ERROR: {e}")
            self.set_status(500)
            self.write({"error": str(e)})


def make_app():
    return tornado.web.Application([
        (r"/register", RegisterHandler),
    ])


if __name__ == "__main__":
    app = make_app()
    app.listen(8888)
    print("Server running on http://localhost:8888")
    tornado.ioloop.IOLoop.current().start()
