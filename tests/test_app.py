
import unittest
import io

from unittest.mock import patch
from types import SimpleNamespace

from app import app


class TestResumeAI(unittest.TestCase):

    # ==========================================
    # TEST CONFIGURATION
    # ==========================================

    def setUp(self):

        self.original_config = app.config.copy()

        app.config.update(
            TESTING=True,
            DEBUG=False,
            PROPAGATE_EXCEPTIONS=False,
            WTF_CSRF_ENABLED=False
        )

        self.client = app.test_client()

        self.test_user = SimpleNamespace(
            id=999,
            name="Test User",
            email="test@example.com"
        )

        self.user_patcher = patch(
            "app.db.session.get",
            return_value=self.test_user
        )

        self.mock_get_user = self.user_patcher.start()

        self.addCleanup(self.user_patcher.stop)

        self.login_test_user()

    def tearDown(self):

        app.config.update(self.original_config)

    def login_test_user(self):

        with self.client.session_transaction() as session:

            session["user_id"] = self.test_user.id

            session.permanent = True

    def logout_test_user(self):

        with self.client.session_transaction() as session:

            session.clear()

    def assert_login_redirect(self, response):

        self.assertEqual(response.status_code, 302)

        self.assertTrue(
            response.headers["Location"].endswith("/login")
        )

    # ==========================================
    # BASIC ROUTE TESTS
    # ==========================================

    def test_homepage(self):

        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)

    def test_login(self):

        response = self.client.get("/login")

        self.assertEqual(response.status_code, 200)

    def test_history(self):

        response = self.client.get("/history")

        self.assertEqual(response.status_code, 200)

    def test_dynamic_user(self):

        response = self.client.get("/user/Karthikeya")

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"Welcome, Karthikeya!",
            response.data
        )

    def test_analysis_id(self):

        response = self.client.get("/history/101")

        self.assertEqual(response.status_code, 200)

        self.assertIn(b"101", response.data)

    def test_invalid_analysis_id(self):

        response = self.client.get("/history/python")

        self.assertEqual(response.status_code, 404)

    def test_analyze_get(self):

        response = self.client.get("/analyze")

        self.assertEqual(response.status_code, 200)

    # ==========================================
    # RESUME FORM VALIDATION TESTS
    # ==========================================

    def test_valid_resume_text(self):

        response = self.client.post(
            "/analyze",
            data={
                "role": "AI Engineer",
                "resume_text": "Python and Git skills",
                "consent": "on"
            }
        )

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"Resume Analysis Results",
            response.data
        )

        self.assertIn(b"Demo Results", response.data)

        self.assertIn(b"85%", response.data)

        self.assertIn(b"AI Engineer", response.data)

    def test_missing_role(self):

        response = self.client.post(
            "/analyze",
            data={
                "role": "",
                "resume_text": "Python and Git",
                "consent": "on"
            }
        )

        self.assertEqual(response.status_code, 400)

        self.assertIn(b"target job role", response.data)

    def test_missing_consent(self):

        response = self.client.post(
            "/analyze",
            data={
                "role": "AI Engineer",
                "resume_text": "Python and Git"
            }
        )

        self.assertEqual(response.status_code, 400)

        self.assertIn(b"consent", response.data)

    def test_missing_resume(self):

        response = self.client.post(
            "/analyze",
            data={
                "role": "AI Engineer",
                "consent": "on"
            }
        )

        self.assertEqual(response.status_code, 400)

        self.assertIn(b"upload or paste", response.data)

    # ==========================================
    # FILE UPLOAD TESTS
    # ==========================================

    def test_pdf_upload(self):

        response = self.client.post(
            "/analyze",
            data={
                "role": "AI Engineer",
                "resume": (
                    io.BytesIO(b"Sample data"),
                    "resume.pdf"
                ),
                "consent": "on"
            },
            content_type="multipart/form-data"
        )

        self.assertEqual(response.status_code, 200)

    def test_docx_upload(self):

        response = self.client.post(
            "/analyze",
            data={
                "role": "AI Engineer",
                "resume": (
                    io.BytesIO(b"Sample data"),
                    "resume.docx"
                ),
                "consent": "on"
            },
            content_type="multipart/form-data"
        )

        self.assertEqual(response.status_code, 200)

    def test_invalid_file_extension(self):

        response = self.client.post(
            "/analyze",
            data={
                "role": "AI Engineer",
                "resume": (
                    io.BytesIO(b"Sample data"),
                    "resume.txt"
                ),
                "consent": "on"
            },
            content_type="multipart/form-data"
        )

        self.assertEqual(response.status_code, 400)

        self.assertIn(b"PDF and DOCX", response.data)

    def test_duplicate_resume_input(self):

        response = self.client.post(
            "/analyze",
            data={
                "role": "AI Engineer",
                "resume_text": "Python and Git",
                "resume": (
                    io.BytesIO(b"Sample data"),
                    "resume.pdf"
                ),
                "consent": "on"
            },
            content_type="multipart/form-data"
        )

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            b"only one resume input method",
            response.data
        )

    def test_oversized_request(self):

        with io.BytesIO(b"x" * (6 * 1024 * 1024)) as file:

            response = self.client.post(
                "/analyze",
                data={
                    "role": "AI Engineer",
                    "resume": (file, "large.pdf"),
                    "consent": "on"
                },
                content_type="multipart/form-data"
            )

            try:

                self.assertEqual(
                    response.status_code,
                    413
                )

            finally:

                response.close()

    # ==========================================
    # ERROR HANDLING TESTS
    # ==========================================

    def test_page_not_found(self):

        response = self.client.get("/unknown")

        self.assertEqual(response.status_code, 404)

        self.assertIn(b"Page not found", response.data)

    def test_method_not_allowed(self):

        response = self.client.post("/")

        self.assertEqual(response.status_code, 405)

        self.assertIn(
            b"HTTP method not allowed",
            response.data
        )

    def test_internal_server_error(self):

        with patch(
            "app.render_template",
            side_effect=RuntimeError("Simulated error")
        ):

            response = self.client.get("/")

            self.assertEqual(response.status_code, 500)

            self.assertIn(
                b"Something went wrong",
                response.data
            )

    def test_html_escaping(self):

        response = self.client.get("/user/%3Cb%3ETest")

        self.assertEqual(response.status_code, 200)

        self.assertIn(b"&lt;b&gt;", response.data)

        self.assertNotIn(b"<b>Test", response.data)

    # ==========================================
    # MOBILE RESPONSIVE TESTS
    # ==========================================

    def test_mobile_menu_button(self):

        response = self.client.get("/")

        self.assertIn(
            b'id="mobile-menu-toggle"',
            response.data
        )

    def test_mobile_navigation(self):

        response = self.client.get("/")

        self.assertIn(
            b'id="mobile-navigation"',
            response.data
        )

    def test_navigation_javascript(self):

        response = self.client.get(
            "/static/js/navigation.js"
        )

        try:

            self.assertEqual(response.status_code, 200)

            self.assertIn(
                b"addEventListener",
                response.data
            )

        finally:

            response.close()

    def test_mobile_menu_accessibility(self):

        response = self.client.get("/")

        self.assertIn(
            b'aria-expanded="false"',
            response.data
        )

        self.assertIn(
            b'aria-controls="mobile-navigation"',
            response.data
        )

    # ==========================================
    # DASHBOARD AND TEMPLATE TESTS
    # ==========================================

    def test_overview_page(self):

        response = self.client.get("/overview")

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"Welcome, Test User!",
            response.data
        )

    def test_skill_gaps_page(self):

        response = self.client.get("/skill-gaps")

        self.assertEqual(response.status_code, 200)

        self.assertIn(b"Skill Gaps", response.data)

    def test_career_roadmap_page(self):

        response = self.client.get("/career-roadmap")

        self.assertEqual(response.status_code, 200)

        self.assertIn(b"Career Roadmap", response.data)

    def test_interview_prep_page(self):

        response = self.client.get("/interview-prep")

        self.assertEqual(response.status_code, 200)

        self.assertIn(b"Interview Prep", response.data)

    def test_settings_page(self):

        response = self.client.get("/settings")

        self.assertEqual(response.status_code, 200)

        self.assertIn(b"Settings", response.data)

    def test_registration_page(self):

        self.logout_test_user()

        response = self.client.get("/register")

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"Create your account",
            response.data
        )

    def test_login_page_content(self):

        self.logout_test_user()

        response = self.client.get("/login")

        self.assertEqual(response.status_code, 200)

        self.assertIn(b"Welcome back", response.data)

        self.assertIn(b"Sign In", response.data)

        self.assertNotIn(b"Preview Mode", response.data)

    def test_shared_template(self):

        response = self.client.get("/overview")

        self.assertIn(
            b'class="sidebar"',
            response.data
        )

        self.assertIn(b"main-footer", response.data)

    def test_css_file(self):

        response = self.client.get(
            "/static/css/style.css"
        )

        try:

            self.assertEqual(response.status_code, 200)

            self.assertIn(
                b".mobile-menu-toggle",
                response.data
            )

        finally:

            response.close()

    # ==========================================
    # FORM AND RESULTS INTEGRATION TESTS
    # ==========================================

    def test_validation_error_display(self):

        response = self.client.post(
            "/analyze",
            data={
                "role": "",
                "resume_text": "Python and Git",
                "consent": "on"
            }
        )

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            b"Unable to submit resume",
            response.data
        )

        self.assertIn(
            b"Please enter your target job role",
            response.data
        )

    def test_preserve_target_role(self):

        response = self.client.post(
            "/analyze",
            data={
                "role": "AI Engineer",
                "resume_text": "Python and Git"
            }
        )

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            b'value="AI Engineer"',
            response.data
        )

    def test_preserve_resume_text(self):

        response = self.client.post(
            "/analyze",
            data={
                "role": "",
                "resume_text": "Python Flask and SQL",
                "consent": "on"
            }
        )

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            b"Python Flask and SQL",
            response.data
        )

    def test_complete_results_page(self):

        response = self.client.post(
            "/analyze",
            data={
                "role": "AI Engineer",
                "resume_text": "Python and Git",
                "consent": "on"
            }
        )

        self.assertEqual(response.status_code, 200)

        expected_sections = [
            b"Resume Analysis Results",
            b"Resume Match Score",
            b"Identified Skills",
            b"Missing Skills",
            b"Resume Improvement Suggestions",
            b"Career Roadmap",
            b"Recommended Projects",
            b"Interview Preparation",
            b"Submission Details"
        ]

        for section in expected_sections:

            with self.subTest(section=section):

                self.assertIn(section, response.data)

    def test_demo_results_notice(self):

        response = self.client.post(
            "/analyze",
            data={
                "role": "AI Engineer",
                "resume_text": "Python and Git",
                "consent": "on"
            }
        )

        normalized_data = b" ".join(
            response.data.split()
        )

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"Demo Results",
            normalized_data
        )

        self.assertIn(
            b"Your resume has not been analyzed by AI",
            normalized_data
        )

    def test_results_html_escaping(self):

        response = self.client.post(
            "/analyze",
            data={
                "role": "<script>alert(1)</script>",
                "resume_text": "Python and Git",
                "consent": "on"
            }
        )

        self.assertEqual(response.status_code, 200)

        self.assertNotIn(
            b"<script>alert(1)</script>",
            response.data
        )

        self.assertIn(b"&lt;script&gt;", response.data)

    def test_empty_analysis_history(self):

        response = self.client.get("/history")

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"No previous analyses available",
            response.data
        )

    # ==========================================
    # TOPIC 17: PROTECTED ROUTE TESTS
    # ==========================================

    def test_unauthenticated_homepage(self):

        self.logout_test_user()

        response = self.client.get("/")

        self.assert_login_redirect(response)

    def test_unauthenticated_history(self):

        self.logout_test_user()

        response = self.client.get("/history")

        self.assert_login_redirect(response)

    def test_unauthenticated_settings(self):

        self.logout_test_user()

        response = self.client.get("/settings")

        self.assert_login_redirect(response)

    def test_unauthenticated_analyze(self):

        self.logout_test_user()

        response = self.client.post(
            "/analyze",
            data={
                "role": "AI Engineer",
                "resume_text": "Python",
                "consent": "on"
            }
        )

        self.assert_login_redirect(response)

    def test_all_protected_routes(self):

        self.logout_test_user()

        protected_routes = [
            "/",
            "/overview",
            "/analyze",
            "/skill-gaps",
            "/career-roadmap",
            "/interview-prep",
            "/history",
            "/settings",
            "/history/101",
            "/user/Karthikeya"
        ]

        for route in protected_routes:

            with self.subTest(route=route):

                response = self.client.get(route)

                self.assert_login_redirect(response)

    # ==========================================
    # PERSONALIZATION TESTS
    # ==========================================

    def test_personalized_sidebar(self):

        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)

        self.assertIn(b"Test User", response.data)

        self.assertIn(
            b"test@example.com",
            response.data
        )

        self.assertIn(b"Logout", response.data)

    def test_personalized_overview(self):

        response = self.client.get("/overview")

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"Welcome, Test User!",
            response.data
        )

    # ==========================================
    # LOGOUT AND SESSION TESTS
    # ==========================================

    def test_logout(self):

        response = self.client.post("/logout")

        self.assert_login_redirect(response)

        with self.client.session_transaction() as session:

            self.assertNotIn("user_id", session)

        response = self.client.get("/")

        self.assert_login_redirect(response)

    def test_logout_get_not_allowed(self):

        response = self.client.get("/logout")

        self.assertEqual(response.status_code, 405)

    def test_deleted_user_session(self):

        self.mock_get_user.return_value = None

        response = self.client.get("/")

        self.assert_login_redirect(response)

        with self.client.session_transaction() as session:

            self.assertNotIn("user_id", session)


# ==========================================
# RUN TESTS
# ==========================================

if __name__ == "__main__":

    unittest.main()
