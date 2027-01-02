
import os
import re
import unittest

from sqlalchemy import select, func
from sqlalchemy.exc import IntegrityError


# ==========================================
# REQUIRE ISOLATED TESTING MODE
# ==========================================

if os.getenv("RESUMEAI_TESTING") != "1":
    raise RuntimeError(
        "Set RESUMEAI_TESTING=1 before running tests."
    )


from app import app
from database import db
from models import User
from security import limiter


# ==========================================
# AUTHENTICATION TEST CLASS
# ==========================================

class TestAuthentication(unittest.TestCase):

    # ======================================
    # TEST SETUP
    # ======================================

    def setUp(self):

        self.original_config = app.config.copy()

        self.addCleanup(
            app.config.update,
            self.original_config
        )

        app.config.update(
            TESTING=True,
            DEBUG=False,
            WTF_CSRF_ENABLED=True
        )

        self.client = app.test_client()

        self.name = "Automated Test User"
        self.email = "automated@example.com"
        self.password = "TestPassword@123"

        self.addCleanup(limiter.reset)

        with app.app_context():

            self.verify_test_database()

            self.addCleanup(self.cleanup_database)

            db.create_all()

        limiter.reset()

    # ======================================
    # DATABASE SAFETY
    # ======================================

    def verify_test_database(self):

        if (
            db.engine.dialect.name != "sqlite"
            or db.engine.url.database != ":memory:"
        ):
            raise RuntimeError(
                "Tests require an in-memory SQLite database."
            )

    # ======================================
    # DATABASE CLEANUP
    # ======================================

    def cleanup_database(self):

        with app.app_context():

            self.verify_test_database()

            try:

                db.session.remove()

                db.drop_all()

            finally:

                db.session.remove()

                db.engine.dispose()

    # ======================================
    # HELPER: GET CSRF TOKEN
    # ======================================

    def get_csrf_token(self, page):

        response = self.client.get(page)

        self.addCleanup(response.close)

        self.assertEqual(response.status_code, 200)

        match = re.search(
            r'name="csrf_token"\s+value="([^"]+)"',
            response.get_data(as_text=True)
        )

        self.assertIsNotNone(
            match,
            "CSRF token not found in the form."
        )

        return match.group(1)

    # ======================================
    # HELPER: CREATE TEST USER
    # ======================================

    def create_user(self):

        with app.app_context():

            user = User(
                name=self.name,
                email=self.email
            )

            user.set_password(self.password)

            db.session.add(user)

            db.session.commit()

            return user.id

    # ======================================
    # HELPER: COUNT USERS
    # ======================================

    def count_users(self):

        with app.app_context():

            return db.session.execute(
                select(func.count()).select_from(User)
            ).scalar_one()

    # ======================================
    # HELPER: REGISTER
    # ======================================

    def register_user(self, **changes):

        data = {
            "name": self.name,
            "email": self.email,
            "password": self.password,
            "confirm_password": self.password,
            "csrf_token": self.get_csrf_token("/register")
        }

        data.update(changes)

        response = self.client.post(
            "/register",
            data=data
        )

        self.addCleanup(response.close)

        return response

    # ======================================
    # HELPER: LOGIN
    # ======================================

    def login_user(self, **changes):

        data = {
            "email": self.email,
            "password": self.password,
            "csrf_token": self.get_csrf_token("/login")
        }

        data.update(changes)

        response = self.client.post(
            "/login",
            data=data
        )

        self.addCleanup(response.close)

        return response

    # ======================================
    # CATEGORY 1: DATABASE AND USER MODEL
    # 5 TESTS
    # ======================================

    # TEST 1
    def test_database_isolation(self):

        with app.app_context():

            self.assertEqual(
                db.engine.dialect.name,
                "sqlite"
            )

            self.assertEqual(
                db.engine.url.database,
                ":memory:"
            )

        self.assertEqual(self.count_users(), 0)

    # TEST 2
    def test_create_user_model(self):

        user_id = self.create_user()

        with app.app_context():

            user = db.session.get(User, user_id)

            self.assertIsNotNone(user)
            self.assertEqual(user.name, self.name)
            self.assertEqual(user.email, self.email)
            self.assertIsNotNone(user.created_at)

    # TEST 3
    def test_password_is_hashed(self):

        user_id = self.create_user()

        with app.app_context():

            user = db.session.get(User, user_id)

            self.assertNotEqual(
                user.password_hash,
                self.password
            )

            self.assertTrue(user.password_hash)

    # TEST 4
    def test_password_verification(self):

        user_id = self.create_user()

        with app.app_context():

            user = db.session.get(User, user_id)

            self.assertTrue(
                user.check_password(self.password)
            )

            self.assertFalse(
                user.check_password("WrongPassword")
            )

    # TEST 5
    def test_database_unique_email_constraint(self):

        self.create_user()

        with app.app_context():

            duplicate = User(
                name="Duplicate User",
                email=self.email
            )

            duplicate.set_password(self.password)

            db.session.add(duplicate)

            try:

                with self.assertRaises(IntegrityError):

                    db.session.commit()

            finally:

                db.session.rollback()

        self.assertEqual(self.count_users(), 1)

    # ======================================
    # CATEGORY 2: USER REGISTRATION
    # 7 TESTS
    # ======================================

    # TEST 6
    def test_successful_registration(self):

        response = self.register_user()

        self.assertEqual(response.status_code, 302)

        self.assertTrue(
            response.headers["Location"].endswith("/login")
        )

        self.assertEqual(self.count_users(), 1)

        with app.app_context():

            user = db.session.execute(
                select(User).where(User.email == self.email)
            ).scalar_one()

            self.assertTrue(
                user.check_password(self.password)
            )

    # TEST 7
    def test_duplicate_registration(self):

        self.create_user()

        response = self.register_user()

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            b"An account with this email already exists.",
            response.data
        )

        self.assertEqual(self.count_users(), 1)

    # TEST 8
    def test_invalid_registration_email(self):

        response = self.register_user(
            email="invalid-email"
        )

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            b"Please enter a valid email address.",
            response.data
        )

        self.assertEqual(self.count_users(), 0)

    # TEST 9
    def test_missing_registration_name(self):

        response = self.register_user(name="")

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            b"Please complete all fields.",
            response.data
        )

        self.assertEqual(self.count_users(), 0)

    # TEST 10
    def test_short_registration_password(self):

        response = self.register_user(
            password="123",
            confirm_password="123"
        )

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            b"Password must contain at least 8 characters.",
            response.data
        )

        self.assertEqual(self.count_users(), 0)

    # TEST 11
    def test_registration_password_mismatch(self):

        response = self.register_user(
            confirm_password="DifferentPassword"
        )

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            b"Passwords do not match.",
            response.data
        )

        self.assertEqual(self.count_users(), 0)

    # TEST 12
    def test_registration_email_normalization(self):

        response = self.register_user(
            email="  AUTOMATED@EXAMPLE.COM  "
        )

        self.assertEqual(response.status_code, 302)

        with app.app_context():

            user = db.session.execute(
                select(User)
            ).scalar_one()

            self.assertEqual(user.email, self.email)

    # ======================================
    # CATEGORY 3: USER LOGIN
    # 6 TESTS
    # ======================================

    # TEST 13
    def test_successful_login(self):

        user_id = self.create_user()

        response = self.login_user()

        self.assertEqual(response.status_code, 302)

        self.assertEqual(
            response.headers["Location"],
            "/"
        )

        with self.client.session_transaction() as session:

            self.assertEqual(
                session["user_id"],
                user_id
            )

    # TEST 14
    def test_login_wrong_password(self):

        self.create_user()

        response = self.login_user(
            password="WrongPassword"
        )

        self.assertEqual(response.status_code, 401)

        self.assertIn(
            b"Invalid email or password.",
            response.data
        )

        with self.client.session_transaction() as session:

            self.assertNotIn("user_id", session)

    # TEST 15
    def test_login_unknown_email(self):

        response = self.login_user(
            email="unknown@example.com"
        )

        self.assertEqual(response.status_code, 401)

        self.assertIn(
            b"Invalid email or password.",
            response.data
        )

    # TEST 16
    def test_login_missing_email(self):

        response = self.login_user(email="")

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            b"Please enter your email and password.",
            response.data
        )

    # TEST 17
    def test_login_missing_password(self):

        response = self.login_user(password="")

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            b"Please enter your email and password.",
            response.data
        )

    # TEST 18
    def test_login_email_normalization(self):

        self.create_user()

        response = self.login_user(
            email="  AUTOMATED@EXAMPLE.COM  "
        )

        self.assertEqual(response.status_code, 302)

        with self.client.session_transaction() as session:

            self.assertIn("user_id", session)

    # ======================================
    # CATEGORY 4: SESSIONS AND LOGOUT
    # 4 TESTS
    # ======================================

    # TEST 19
    def test_session_is_permanent(self):

        self.create_user()

        self.login_user()

        with self.client.session_transaction() as session:

            self.assertTrue(session.permanent)

        self.assertEqual(
            app.permanent_session_lifetime.total_seconds(),
            1800
        )

    # TEST 20
    def test_session_persists_between_requests(self):

        self.create_user()

        self.login_user()

        response = self.client.get("/")

        self.addCleanup(response.close)

        self.assertEqual(response.status_code, 200)

        response = self.client.get("/overview")

        self.addCleanup(response.close)

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"Automated Test User",
            response.data
        )

    # TEST 21
    def test_logout_clears_authenticated_session(self):

        self.create_user()

        self.login_user()

        token = self.get_csrf_token("/")

        response = self.client.post(
            "/logout",
            data={"csrf_token": token}
        )

        self.addCleanup(response.close)

        self.assertEqual(response.status_code, 302)

        self.assertTrue(
            response.headers["Location"].endswith("/login")
        )

        with self.client.session_transaction() as session:

            self.assertNotIn("user_id", session)

        response = self.client.get("/")

        self.addCleanup(response.close)

        self.assertEqual(response.status_code, 302)

    # TEST 22
    def test_guest_cannot_access_protected_routes(self):

        routes = [
            "/",
            "/overview",
            "/analyze",
            "/skill-gaps",
            "/career-roadmap",
            "/interview-prep",
            "/history",
            "/settings",
            "/history/101",
            "/user/Test"
        ]

        for route in routes:

            with self.subTest(route=route):

                response = self.client.get(route)

                self.addCleanup(response.close)

                self.assertEqual(
                    response.status_code,
                    302
                )

                self.assertTrue(
                    response.headers["Location"].endswith(
                        "/login"
                    )
                )

    # ======================================
    # CATEGORY 5: CSRF PROTECTION
    # 4 TESTS
    # ======================================

    # TEST 23
    def test_login_without_csrf_token(self):

        response = self.client.post(
            "/login",
            data={
                "email": self.email,
                "password": self.password
            }
        )

        self.addCleanup(response.close)

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            b"Invalid Security Token",
            response.data
        )

    # TEST 24
    def test_registration_without_csrf_token(self):

        response = self.client.post(
            "/register",
            data={
                "name": self.name,
                "email": self.email,
                "password": self.password,
                "confirm_password": self.password
            }
        )

        self.addCleanup(response.close)

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            b"Invalid Security Token",
            response.data
        )

        self.assertEqual(self.count_users(), 0)

    # TEST 25
    def test_logout_without_csrf_token(self):

        self.create_user()

        self.login_user()

        response = self.client.post("/logout")

        self.addCleanup(response.close)

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            b"Invalid Security Token",
            response.data
        )

        with self.client.session_transaction() as session:

            self.assertIn("user_id", session)

    # TEST 26
    def test_invalid_csrf_token(self):

        self.create_user()

        response = self.login_user(
            csrf_token="invalid-security-token"
        )

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            b"Invalid Security Token",
            response.data
        )

        with self.client.session_transaction() as session:

            self.assertNotIn("user_id", session)

    # ======================================
    # CATEGORY 6: RATE LIMITING
    # 2 TESTS
    # ======================================

    # TEST 27
    def test_login_rate_limit(self):

        self.create_user()

        for attempt in range(5):

            with self.subTest(attempt=attempt + 1):

                response = self.login_user(
                    password="WrongPassword"
                )

                self.assertEqual(
                    response.status_code,
                    401
                )

        response = self.login_user(
            password="WrongPassword"
        )

        self.assertEqual(response.status_code, 429)

        self.assertIn(
            b"Too Many Requests",
            response.data
        )

    # TEST 28
    def test_registration_rate_limit(self):

        self.create_user()

        for attempt in range(3):

            with self.subTest(attempt=attempt + 1):

                response = self.register_user()

                self.assertEqual(
                    response.status_code,
                    400
                )

        response = self.register_user()

        self.assertEqual(response.status_code, 429)

        self.assertIn(
            b"Too Many Requests",
            response.data
        )

        self.assertEqual(self.count_users(), 1)

    # ======================================
    # CATEGORY 7: SECURITY HEADERS
    # 2 TESTS
    # ======================================

    # TEST 29
    def test_security_response_headers(self):

        response = self.client.get("/login")

        self.addCleanup(response.close)

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.headers["X-Content-Type-Options"],
            "nosniff"
        )

        self.assertEqual(
            response.headers["X-Frame-Options"],
            "DENY"
        )

        self.assertEqual(
            response.headers["Referrer-Policy"],
            "no-referrer"
        )

        self.assertIn(
            "default-src 'self'",
            response.headers["Content-Security-Policy"]
        )

        self.assertIn(
            "frame-ancestors 'none'",
            response.headers["Content-Security-Policy"]
        )

        self.assertEqual(
            response.headers["Cache-Control"],
            "no-store"
        )

    # TEST 30
    def test_session_cookie_security(self):

        self.create_user()

        response = self.login_user()

        self.assertEqual(response.status_code, 302)

        cookies = response.headers.getlist("Set-Cookie")

        session_cookie = next(
            (
                cookie for cookie in cookies
                if cookie.startswith("resumeai_session=")
            ),
            ""
        )

        self.assertTrue(session_cookie)

        self.assertIn("HttpOnly", session_cookie)

        self.assertIn("SameSite=Lax", session_cookie)


# ==========================================
# RUN TESTS
# ==========================================

if __name__ == "__main__":

    unittest.main()
