import unittest
import io
from unittest.mock import patch
from app import app


class TestResumeAI(unittest.TestCase):

    def setUp(self):
        self.original_config = app.config.copy()

        app.config.update(
            TESTING=True,
            DEBUG=False,
            PROPAGATE_EXCEPTIONS=False
        )

        self.client = app.test_client()

    def tearDown(self):
        app.config.update(self.original_config)

    # 1. Test homepage
    def test_homepage(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    # 2. Test login route
    def test_login(self):
        response = self.client.get("/login")
        self.assertEqual(response.status_code, 200)

    # 3. Test analysis history
    def test_history(self):
        response = self.client.get("/history")
        self.assertEqual(response.status_code, 200)

    # 4. Test dynamic user route
    def test_dynamic_user(self):
        response = self.client.get("/user/Karthikeya")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Welcome, Karthikeya!", response.data)

    # 5. Test dynamic analysis ID
    def test_analysis_id(self):
        response = self.client.get("/history/101")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"101", response.data)

    # 6. Test invalid analysis ID
    def test_invalid_analysis_id(self):
        response = self.client.get("/history/python")
        self.assertEqual(response.status_code, 404)

    # 7. Test GET analysis route
    def test_analyze_get(self):
        response = self.client.get("/analyze")
        self.assertEqual(response.status_code, 200)

    # 8. Test valid pasted resume
    def test_valid_resume_text(self):
        response = self.client.post("/analyze", data={
            "role": "AI Engineer",
            "resume_text": "Python and Git skills",
            "consent": "on"
        })

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Resume Analysis Results", response.data)
        self.assertIn(b"Demo Results", response.data)
        self.assertIn(b"85%", response.data)
        self.assertIn(b"AI Engineer", response.data)

    # 9. Test missing job role
    def test_missing_role(self):
        response = self.client.post("/analyze", data={
            "role": "",
            "resume_text": "Python skills",
            "consent": "on"
        })

        self.assertEqual(response.status_code, 400)
        self.assertIn(b"target job role", response.data)

    # 10. Test missing consent
    def test_missing_consent(self):
        response = self.client.post("/analyze", data={
            "role": "AI Engineer",
            "resume_text": "Python skills"
        })

        self.assertEqual(response.status_code, 400)
        self.assertIn(b"consent", response.data)

    # 11. Test missing resume
    def test_missing_resume(self):
        response = self.client.post("/analyze", data={
            "role": "AI Engineer",
            "consent": "on"
        })

        self.assertEqual(response.status_code, 400)
        self.assertIn(b"upload or paste", response.data)

    # 12. Test PDF extension acceptance
    def test_pdf_upload(self):
        response = self.client.post("/analyze", data={
            "role": "AI Engineer",
            "consent": "on",
            "resume": (io.BytesIO(b"Sample data"), "resume.pdf")
        })

        self.assertEqual(response.status_code, 200)

    # 13. Test DOCX extension acceptance
    def test_docx_upload(self):
        response = self.client.post("/analyze", data={
            "role": "AI Engineer",
            "consent": "on",
            "resume": (io.BytesIO(b"Sample data"), "resume.docx")
        })

        self.assertEqual(response.status_code, 200)

    # 14. Test unsupported file extension
    def test_invalid_file_extension(self):
        response = self.client.post("/analyze", data={
            "role": "AI Engineer",
            "consent": "on",
            "resume": (io.BytesIO(b"Sample data"), "resume.txt")
        })

        self.assertEqual(response.status_code, 400)
        self.assertIn(b"PDF and DOCX", response.data)

    # 15. Test duplicate resume input
    def test_duplicate_resume_input(self):
        response = self.client.post("/analyze", data={
            "role": "AI Engineer",
            "resume_text": "Python skills",
            "consent": "on",
            "resume": (io.BytesIO(b"Sample data"), "resume.pdf")
        })

        self.assertEqual(response.status_code, 400)
        self.assertIn(b"only one resume input method", response.data)

    # 16. Test oversized request
    def test_oversized_request(self):
        large_file = io.BytesIO(b"x" * (6 * 1024 * 1024))

        response = self.client.post("/analyze", data={
            "role": "AI Engineer",
            "consent": "on",
            "resume": (large_file, "large.pdf")
        })

        self.assertEqual(response.status_code, 413)

    # 17. Test custom 404 handler
    def test_page_not_found(self):
        response = self.client.get("/unknown")

        self.assertEqual(response.status_code, 404)
        self.assertIn(b"Page not found", response.data)

    # 18. Test custom 405 handler
    def test_method_not_allowed(self):
        response = self.client.post("/")

        self.assertEqual(response.status_code, 405)
        self.assertIn(b"HTTP method not allowed", response.data)

    # 19. Test custom 500 handler
    def test_internal_server_error(self):
        with patch(
            "app.render_template",
            side_effect=RuntimeError("Simulated error")
        ):
            response = self.client.get("/")

        self.assertEqual(response.status_code, 500)
        self.assertIn(b"Something went wrong", response.data)

    # 20. Test HTML escaping
    def test_html_escaping(self):
        response = self.client.get("/user/%3Cb%3ETest%3C%2Fb%3E".replace(
            "%3C%2Fb%3E", ""
        ))

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"&lt;b&gt;Test", response.data)
        self.assertNotIn(b"<b>Test", response.data)

    
    def test_mobile_menu_button(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'id="mobile-menu-toggle"', response.data)

    def test_mobile_navigation(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'id="mobile-navigation"', response.data)

    def test_navigation_javascript(self):
        response = self.client.get("/static/js/navigation.js")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"addEventListener", response.data)
        response.close()

    def test_mobile_menu_accessibility(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'aria-expanded="false"', response.data)
        self.assertIn(b'aria-controls="mobile-navigation"', response.data)
    
    # ========================================
    # TOPIC 12 - INTEGRATION TESTING
    # ========================================

    def test_overview_page(self):
        response = self.client.get("/overview")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Welcome to ResumeAI", response.data)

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
        response = self.client.get("/register")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Create your account", response.data)

    def test_login_page_content(self):
        response = self.client.get("/login")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Welcome back", response.data)
        self.assertIn(b"Preview Mode", response.data)

    def test_shared_template(self):
        response = self.client.get("/overview")
        self.assertIn(b'class="sidebar"', response.data)
        self.assertIn(b'class="main-footer"', response.data)

    def test_css_file(self):
        response = self.client.get("/static/css/style.css")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b".mobile-menu-toggle", response.data)
        response.close()

    def test_validation_error_display(self):
        response = self.client.post("/analyze", data={
            "role": "",
            "resume_text": "Python and Git",
            "consent": "on"
        })

        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Unable to submit resume", response.data)
        self.assertIn(b"Please enter your target job role", response.data)

    def test_preserve_target_role(self):
        response = self.client.post("/analyze", data={
            "role": "AI Engineer",
            "resume_text": "Python and Git"
        })

        self.assertEqual(response.status_code, 400)
        self.assertIn(b'value="AI Engineer"', response.data)

    def test_preserve_resume_text(self):
        response = self.client.post("/analyze", data={
            "role": "",
            "resume_text": "Python Flask and SQL",
            "consent": "on"
        })

        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Python Flask and SQL", response.data)

    def test_complete_results_page(self):
        response = self.client.post("/analyze", data={
            "role": "AI Engineer",
            "resume_text": "Python and Git",
            "consent": "on"
        })

        self.assertEqual(response.status_code, 200)

        sections = [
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

        for section in sections:
            with self.subTest(section=section):
                self.assertIn(section, response.data)

    def test_demo_results_notice(self):
        response = self.client.post("/analyze", data={
            "role": "AI Engineer",
            "resume_text": "Python and Git",
            "consent": "on"
        })

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Demo Results", response.data)
        self.assertIn(b"Your resume has not been analyzed by AI",
                      response.data)

    def test_results_html_escaping(self):
        response = self.client.post("/analyze", data={
            "role": "<script>alert(1)</script>",
            "resume_text": "Python and Git",
            "consent": "on"
        })

        self.assertEqual(response.status_code, 200)
        self.assertNotIn(b"<script>alert(1)</script>",
                         response.data)
        self.assertIn(b"&lt;script&gt;", response.data)

    def test_empty_analysis_history(self):
        response = self.client.get("/history")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"No previous analyses available",
                      response.data)

if __name__ == "__main__":
    unittest.main()