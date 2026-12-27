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
        self.assertIn(b"Validation successful", response.data)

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


if __name__ == "__main__":
    unittest.main()