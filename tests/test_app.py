
import os
import unittest

from io import BytesIO
from types import SimpleNamespace
from unittest.mock import patch

os.environ["RESUMEAI_TESTING"] = "1"

from app import app, limiter, get_processing_results
from test_ai_integration import create_mock_result

from pdf_extraction_practice import (
    create_sample_pdf,
    create_blank_pdf,
    create_encrypted_pdf
)

from docx_extraction_practice import (
    create_sample_docx,
    create_blank_docx
)

from document_error_practice import (
    create_image_only_pdf,
    create_corrupted_xml_docx
)

from processing_security_practice import (
    create_multi_page_pdf
)


class TestResumeAI(unittest.TestCase):

    def setUp(self):

        if app.config["SQLALCHEMY_DATABASE_URI"] != "sqlite:///:memory:":
            raise RuntimeError("Tests must use in-memory SQLite.")

        self.ai_patcher = patch(
            "app.analyze_resume_completely",
            side_effect=lambda **kwargs: create_mock_result()
        )

        self.mock_ai = self.ai_patcher.start()
        self.addCleanup(self.ai_patcher.stop)

        self.original_config = {
            key: app.config.get(key)
            for key in [
                "TESTING",
                "DEBUG",
                "PROPAGATE_EXCEPTIONS",
                "WTF_CSRF_ENABLED"
            ]
        }

        app.config.update(
            TESTING=True,
            DEBUG=False,
            PROPAGATE_EXCEPTIONS=False,
            WTF_CSRF_ENABLED=False
        )

        self.client = app.test_client()

        limiter.reset()

        self.mock_user = SimpleNamespace(
            id=999,
            name="Test User",
            email="test@example.com"
        )

        self.user_patcher = patch(
            "app.db.session.get",
            return_value=self.mock_user
        )

        self.mock_get_user = self.user_patcher.start()

        with self.client.session_transaction() as session:
            session["user_id"] = 999
            session.permanent = True

    def tearDown(self):

        self.user_patcher.stop()

        limiter.reset()

        app.config.update(self.original_config)

    # ==========================================
    # HELPER METHODS
    # ==========================================

    def submit_text(self, text="Python and Git", **changes):

        data = {
            "role": "AI Engineer",
            "resume_text": text,
            "consent": "on"
        }

        data.update(changes)

        return self.client.post(
            "/analyze",
            data=data
        )

    def submit_file(self, filename, file_data):

        return self.client.post(
            "/analyze",
            data={
                "role": "AI Engineer",
                "consent": "on",
                "resume": (
                    BytesIO(file_data),
                    filename
                )
            },
            content_type="multipart/form-data"
        )

    def sign_out(self):

        with self.client.session_transaction() as session:
            session.clear()

    # ==========================================
    # DASHBOARD TESTS
    # ==========================================

    def test_homepage(self):

        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"ResumeAI", response.data)
        self.assertIn(b"Analyze Resume with AI", response.data)

    def test_css_file(self):

        response = self.client.get("/static/css/style.css")

        self.addCleanup(response.close)

        self.assertEqual(response.status_code, 200)
        self.assertIn(b".processing-stats", response.data)

    def test_shared_template(self):

        response = self.client.get("/overview")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'class="sidebar"', response.data)
        self.assertIn(b'class="main-footer"', response.data)

    def test_overview_page(self):

        response = self.client.get("/overview")

        self.assertEqual(response.status_code, 200)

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

    def test_history(self):

        response = self.client.get("/history")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Analysis History", response.data)

    def test_empty_analysis_history(self):

        response = self.client.get("/history")

        self.assertIn(
            b"No previous analyses available",
            response.data
        )

    def test_settings_page(self):

        response = self.client.get("/settings")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Settings", response.data)

    # ==========================================
    # ROUTE TESTS
    # ==========================================

    def test_analyze_get(self):

        response = self.client.get("/analyze")

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"GET request received successfully",
            response.data
        )

    def test_dynamic_user(self):

        response = self.client.get("/user/Karthikeya")

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"Welcome, Karthikeya!",
            response.data
        )

    def test_analysis_id(self):

        response = self.client.get("/history/5")

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"Viewing Resume Analysis ID: 5",
            response.data
        )

    def test_invalid_analysis_id(self):

        response = self.client.get("/history/abc")

        self.assertEqual(response.status_code, 404)

    def test_html_escaping(self):

        response = self.client.get(
            "/user/%3Cb%3ETest"
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"&lt;b&gt;Test", response.data)
        self.assertNotIn(b"<b>Test", response.data)

    # ==========================================
    # RESUME TEXT TESTS
    # ==========================================

    def test_valid_resume_text(self):

        response = self.submit_text()

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"AI analysis completed successfully.",
            response.data
        )

        self.mock_ai.assert_called_once_with(
            resume_text="Python and Git",
            target_role="AI Engineer",
            consent=True
        )

        self.assertNotIn(
            b"Python and Git",
            response.data
        )

    def test_missing_role(self):

        response = self.submit_text(role="")

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_missing_consent(self):

        response = self.submit_text(consent="")

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_missing_resume(self):

        response = self.submit_text("")

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_duplicate_resume_input(self):

        response = self.client.post(
            "/analyze",
            data={
                "role": "AI Engineer",
                "resume_text": "Python",
                "consent": "on",
                "resume": (
                    BytesIO(create_sample_pdf()),
                    "resume.pdf"
                )
            },
            content_type="multipart/form-data"
        )

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_whitespace_resume(self):

        response = self.submit_text(" \n\t ")

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_long_target_role(self):

        response = self.submit_text(role="A" * 101)

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_long_resume_text(self):

        response = self.submit_text("A" * 50001)

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_text_normalization(self):

        response = self.submit_text(
            "  Skills:   Python\tFlask  "
        )

        self.assertEqual(response.status_code, 200)

        self.mock_ai.assert_called_once()

        self.assertEqual(
            self.mock_ai.call_args.kwargs["resume_text"],
            "Skills: Python Flask"
        )

        self.assertNotIn(
            b"Skills: Python Flask",
            response.data
        )

    # ==========================================
    # FILE UPLOAD TESTS
    # ==========================================

    def test_pdf_upload(self):

        response = self.submit_file(
            "resume.pdf",
            create_sample_pdf()
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"PDF document", response.data)

        self.mock_ai.assert_called_once()

        text = self.mock_ai.call_args.kwargs["resume_text"]

        self.assertIn("Sample Candidate", text)
        self.assertIn("AI Resume Analyzer", text)

        self.assertNotIn(
            b"Sample Candidate",
            response.data
        )

        self.assertNotIn(
            b"AI Resume Analyzer",
            response.data
        )

    def test_docx_upload(self):

        response = self.submit_file(
            "resume.docx",
            create_sample_docx()
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"DOCX document", response.data)

        self.mock_ai.assert_called_once()

        text = self.mock_ai.call_args.kwargs["resume_text"]

        self.assertIn("Sample Candidate", text)
        self.assertIn("Python | Beginner", text)

        self.assertNotIn(
            b"Sample Candidate",
            response.data
        )

        self.assertNotIn(
            b"Python | Beginner",
            response.data
        )

    def test_invalid_file_extension(self):

        response = self.submit_file(
            "resume.txt",
            b"Python and Flask"
        )

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_fake_pdf_upload(self):

        response = self.submit_file(
            "resume.pdf",
            b"Not a PDF document"
        )

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_fake_docx_upload(self):

        response = self.submit_file(
            "resume.docx",
            b"Not a DOCX document"
        )

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_empty_file_upload(self):

        response = self.submit_file(
            "resume.pdf",
            b""
        )

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_blank_pdf_upload(self):

        response = self.submit_file(
            "resume.pdf",
            create_blank_pdf()
        )

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_blank_docx_upload(self):

        response = self.submit_file(
            "resume.docx",
            create_blank_docx()
        )

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_encrypted_pdf_upload(self):

        response = self.submit_file(
            "resume.pdf",
            create_encrypted_pdf()
        )

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_image_only_pdf_upload(self):

        response = self.submit_file(
            "resume.pdf",
            create_image_only_pdf()
        )

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_corrupted_pdf_upload(self):

        response = self.submit_file(
            "resume.pdf",
            b"%PDF-1.7\nInvalid content"
        )

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_corrupted_docx_upload(self):

        response = self.submit_file(
            "resume.docx",
            create_corrupted_xml_docx()
        )

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_pdf_page_limit(self):

        response = self.submit_file(
            "resume.pdf",
            create_multi_page_pdf(21)
        )

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_uppercase_file_extension(self):

        response = self.submit_file(
            "RESUME.PDF",
            create_sample_pdf()
        )

        self.assertEqual(response.status_code, 200)
        self.mock_ai.assert_called_once()

    def test_mismatched_file_content(self):

        response = self.submit_file(
            "resume.pdf",
            create_sample_docx()
        )

        self.assertEqual(response.status_code, 400)
        self.mock_ai.assert_not_called()

    def test_oversized_request(self):

        response = self.client.post(
            "/analyze",
            data=b"A" * (6 * 1024 * 1024),
            content_type="application/x-www-form-urlencoded"
        )

        self.assertEqual(response.status_code, 413)
        self.mock_ai.assert_not_called()

    # ==========================================
    # AUTHENTICATION PAGE TESTS
    # ==========================================

    def test_login(self):

        response = self.client.get("/login")

        self.assertEqual(response.status_code, 200)

    def test_login_page_content(self):

        response = self.client.get("/login")

        self.assertIn(b"Sign In", response.data)
        self.assertIn(b'name="email"', response.data)
        self.assertIn(b'name="password"', response.data)

    def test_registration_page(self):

        response = self.client.get("/register")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Create Account", response.data)

    def test_logout(self):

        response = self.client.post("/logout")

        self.assertEqual(response.status_code, 302)

        with self.client.session_transaction() as session:
            self.assertNotIn("user_id", session)

    def test_logout_get_not_allowed(self):

        response = self.client.get("/logout")

        self.assertEqual(response.status_code, 405)

    # ==========================================
    # PERSONALIZATION TESTS
    # ==========================================

    def test_personalized_sidebar(self):

        response = self.client.get("/")

        self.assertIn(b"Test User", response.data)
        self.assertIn(b"test@example.com", response.data)

    def test_personalized_overview(self):

        response = self.client.get("/overview")

        self.assertIn(b"Test User", response.data)

    def test_deleted_user_session(self):

        self.mock_get_user.return_value = None

        response = self.client.get("/")

        self.assertEqual(response.status_code, 302)

        with self.client.session_transaction() as session:
            self.assertNotIn("user_id", session)

    # ==========================================
    # PROTECTED ROUTE TESTS
    # ==========================================

    def test_unauthenticated_homepage(self):

        self.sign_out()

        response = self.client.get("/")

        self.assertEqual(response.status_code, 302)

        self.assertTrue(
            response.location.endswith("/login")
        )

    def test_unauthenticated_analyze(self):

        self.sign_out()

        response = self.submit_text()

        self.assertEqual(response.status_code, 302)
        self.mock_ai.assert_not_called()

    def test_unauthenticated_history(self):

        self.sign_out()

        response = self.client.get("/history")

        self.assertEqual(response.status_code, 302)

    def test_unauthenticated_settings(self):

        self.sign_out()

        response = self.client.get("/settings")

        self.assertEqual(response.status_code, 302)

    def test_all_protected_routes(self):

        self.sign_out()

        routes = [
            "/",
            "/analyze",
            "/overview",
            "/skill-gaps",
            "/career-roadmap",
            "/interview-prep",
            "/history",
            "/settings",
            "/user/Test",
            "/history/1"
        ]

        for route in routes:

            with self.subTest(route=route):

                response = self.client.get(route)

                self.assertEqual(
                    response.status_code,
                    302
                )

                self.assertTrue(
                    response.location.endswith("/login")
                )

    # ==========================================
    # MOBILE NAVIGATION TESTS
    # ==========================================

    def test_mobile_menu_button(self):

        response = self.client.get("/")

        self.assertIn(
            b'id="mobile-menu-toggle"',
            response.data
        )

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

        self.addCleanup(response.close)

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"aria-expanded",
            response.data
        )

    # ==========================================
    # ERROR HANDLING TESTS
    # ==========================================

    def test_page_not_found(self):

        response = self.client.get("/unknown-page")

        self.assertEqual(response.status_code, 404)

    def test_method_not_allowed(self):

        response = self.client.post("/overview")

        self.assertEqual(response.status_code, 405)

    def test_internal_server_error(self):

        with patch(
            "app.render_template",
            side_effect=RuntimeError("Simulated error")
        ):

            response = self.client.get("/")

        self.assertEqual(response.status_code, 500)

    def test_validation_error_display(self):

        response = self.submit_text(role="")

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            b"Please enter your target job role.",
            response.data
        )

        self.mock_ai.assert_not_called()

    def test_preserve_target_role(self):

        response = self.submit_text(
            "",
            role="Machine Learning Engineer"
        )

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            b'value="Machine Learning Engineer"',
            response.data
        )

        self.mock_ai.assert_not_called()

    def test_resume_text_not_redisplayed_on_error(self):

        response = self.submit_text(
            "Python Flask SQL",
            role=""
        )

        self.assertEqual(response.status_code, 400)

        self.assertNotIn(
            b"Python Flask SQL",
            response.data
        )

        self.mock_ai.assert_not_called()

    # ==========================================
    # RESULTS PAGE TESTS
    # ==========================================

    def test_complete_results_page(self):

        response = self.submit_text()

        self.assertEqual(response.status_code, 200)

        sections = [
            b"AI Analysis Results",
            b"AI analysis completed successfully.",
            b"Characters",
            b"Words",
            b"Lines",
            b"Identified Skills",
            b"Recommended Skills",
            b"Career Recommendation",
            b"Resume Match Score",
            b"Career Roadmap",
            b"Recommended Projects",
            b"Interview Preparation",
            b"Privacy and Security",
            b"qwen3:4b"
        ]

        for section in sections:

            with self.subTest(section=section):

                self.assertIn(
                    section.lower(),
                    response.data.lower()
                )

        self.assertNotIn(
            b"Extracted Resume Text",
            response.data
        )

    def test_ai_completion_notice(self):

        response = self.submit_text()

        normalized_data = b" ".join(
            response.data.split()
        )

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"AI analysis completed successfully.",
            normalized_data
        )

        self.assertNotIn(
            b"Your resume has not been analyzed by AI.",
            normalized_data
        )

        self.assertNotIn(
            b"Demo Results",
            normalized_data
        )

        self.assertNotIn(
            b"85%",
            normalized_data
        )

    def test_results_html_escaping(self):

        result = create_mock_result()

        result["analysis"]["career_recommendation"] = (
            '<script>alert("test")</script>'
        )

        self.mock_ai.side_effect = None
        self.mock_ai.return_value = result

        response = self.submit_text()

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"&lt;script&gt;",
            response.data
        )

        self.assertNotIn(
            b'<script>alert("test")</script>',
            response.data
        )

    def test_processing_statistics(self):

        results = get_processing_results(
            "AI Engineer",
            "Python Flask\nSQL",
            "No file uploaded",
            "Pasted text"
        )

        self.assertEqual(
            results["resume_characters"],
            16
        )

        self.assertEqual(
            results["word_count"],
            3
        )

        self.assertEqual(
            results["line_count"],
            2
        )

        self.assertTrue(
            results["processing_successful"]
        )

        self.assertFalse(
            results["ai_analyzed"]
        )

        self.assertNotIn(
            "resume_text",
            results
        )

    def test_pasted_text_source(self):

        response = self.submit_text()

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"Pasted text",
            response.data
        )

        self.assertNotIn(
            b"No file uploaded",
            response.data
        )

    def test_resume_storage_notice(self):

        response = self.submit_text()

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"<dt>Permanent Analysis Storage</dt>",
            response.data
        )

        self.assertIn(
            b"<dd>Not implemented</dd>",
            response.data
        )

    # ==========================================
    # SECURITY TESTS
    # ==========================================

    def test_upload_rate_limit(self):

        for number in range(10):

            response = self.submit_text()

            self.assertEqual(
                response.status_code,
                200,
                msg=f"Request {number + 1} failed"
            )

        response = self.submit_text()

        self.assertEqual(response.status_code, 429)

        self.assertIn(
            b"Too Many Requests",
            response.data
        )

    def test_rate_limit_account_isolation(self):

        for _ in range(10):

            response = self.submit_text()

            self.assertEqual(
                response.status_code,
                200
            )

        response = self.submit_text()

        self.assertEqual(response.status_code, 429)

        self.mock_get_user.return_value = SimpleNamespace(
            id=1000,
            name="Second User",
            email="second@example.com"
        )

        with self.client.session_transaction() as session:
            session["user_id"] = 1000

        response = self.submit_text()

        self.assertEqual(response.status_code, 200)

    def test_results_cache_control(self):

        response = self.submit_text()

        self.assertIn(
            "no-store",
            response.headers.get("Cache-Control", "")
        )

    def test_results_security_headers(self):

        response = self.submit_text()

        self.assertEqual(
            response.headers.get("X-Content-Type-Options"),
            "nosniff"
        )

        self.assertEqual(
            response.headers.get("X-Frame-Options"),
            "DENY"
        )

        self.assertIn(
            "default-src 'self'",
            response.headers.get(
                "Content-Security-Policy",
                ""
            )
        )


if __name__ == "__main__":

    unittest.main()
