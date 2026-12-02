from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse


User = get_user_model()


class AuthenticationPagesTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(
            username="skywalker",
            password="Unique-Password-984!",
            first_name="Luke",
            last_name="Skywalker",
            email="luke@example.com",
        )

    def test_home_requires_authentication(self):
        response = self.client.get(reverse("home"))

        self.assertRedirects(response, f"{reverse('login')}?next=/")

    def test_registration_has_required_profile_fields_and_custom_css(self):
        response = self.client.get(reverse("register"))

        for field in ("first_name", "last_name", "username", "email", "password1"):
            self.assertContains(response, f'name="{field}"')
        self.assertContains(response, "accounts/css/register.css")

    def test_login_page_has_custom_css_and_registration_link(self):
        response = self.client.get(reverse("login"))

        self.assertContains(response, "accounts/css/login.css")
        self.assertContains(response, reverse("register"))

    def test_registration_creates_user_and_redirects_to_login(self):
        response = self.client.post(
            reverse("register"),
            {
                "first_name": "Ahsoka",
                "last_name": "Tano",
                "username": "ahsoka",
                "email": "ahsoka@example.com",
                "password1": "Very-Unique-Password-729!",
                "password2": "Very-Unique-Password-729!",
            },
        )

        self.assertRedirects(response, reverse("login"))
        user = User.objects.get(username="ahsoka")
        self.assertEqual(user.first_name, "Ahsoka")
        self.assertEqual(user.last_name, "Tano")
        self.assertEqual(user.email, "ahsoka@example.com")

    def test_login_redirects_to_protected_home(self):
        response = self.client.post(
            reverse("login"),
            {"username": "skywalker", "password": "Unique-Password-984!"},
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Welcome, Luke!")
        self.assertContains(response, "Log out")
        self.assertContains(response, "accounts/css/home.css")

    def test_logout_requires_post_and_renders_logout_page(self):
        self.client.force_login(self.user)

        get_response = self.client.get(reverse("logged_out"))
        self.assertEqual(get_response.status_code, 405)
        self.assertTrue(self.client.session.get("_auth_user_id"))

        response = self.client.post(reverse("logged_out"), follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "You’re logged out")
        self.assertContains(response, "accounts/css/logged_out.css")

    def test_logout_clears_session_and_protected_home_redirects(self):
        self.client.force_login(self.user)
        self.client.post(reverse("logged_out"))

        response = self.client.get(reverse("home"))

        self.assertRedirects(response, f"{reverse('login')}?next=/")
