import logging
from DB.DB_Queries import Query


class Util:

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.query = Query()

    def register_user(self, data):
        self.logger.info("ENTERED REGISTER USER FUNCTION")

        try:
            email = data.get("email")

            exist = self.query.get_data_by_email(email)

            if exist:
                return {"status": False, "message": "User already exists"}

            response = self.query.insert_user_data(data)

            return {"status": True, "message": response}

        except Exception as e:
            self.logger.error(f"ERROR: {e}")
            return {"status": False, "error": str(e)}
