class LoginPage:
    def __init__(self, page):
        self.page = page

    def load(self, url):
        self.page.goto(url)
        self.page.wait_for_selector("#user-name")

    def login(self, username, password):
        self.page.fill("#user-name", username)
        self.page.fill("#password", password)
        self.page.click("#login-button")