import logging
from DB.DB_Connection import get_connection
from Services.constants import SUCCESSFUL_REGISTRATION


class Query:

    def __init__(self):
        self.logger = logging.getLogger(__name__)

    def insert_user_data(self, data):
        self.logger.info("ENTERED INSERT USER DATA")

        try:
            first_name = data.get("fname")
            last_name = data.get("lname")
            email = data.get("email")
            mobile_number = data.get("pnumber")
            country = data.get("country")

            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO UserAccount 
                (fname, lname, email, phnumber, country)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (first_name, last_name, email, mobile_number, country)
            )

            conn.commit()
            cursor.close()
            conn.close()

            return SUCCESSFUL_REGISTRATION

        except Exception as e:
            self.logger.error(f"ERROR: {e}")
            return str(e)

    def get_data_by_email(self, email):
        self.logger.info("ENTERED GET DATA BY EMAIL")

        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute(
                "SELECT * FROM UserAccount WHERE email=%s",
                (email,)
            )

            response = cursor.fetchone()

            cursor.close()
            conn.close()

            return response

        except Exception as e:
            self.logger.error(f"ERROR: {e}")
            return None
