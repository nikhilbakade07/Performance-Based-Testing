import random
from playwright.sync_api import sync_playwright, expect

def run_first_time_user_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # URL: Added 'the-internet' subdomain
        page.goto("https://the-internet.herokuapp.com/")

        # Challenge Twist: 3 Random Clicks
        print("Executing Challenge Twist...")
        links = page.locator("li a").all()
        for _ in range(3):
            target = random.choice(links)
            target.click()
            page.go_back()

        # Navigate to Login
        page.get_by_text("Form Authentication").click()

        # Validation: Empty Fields
        page.get_by_role("button", name="Login").click()
        expect(page.locator("#flash")).to_be_visible()
        print("Validation Check: Passed.")

        # Successful Login
        page.fill("#username", "tomsmith")
        page.fill("#password", "SuperSecretPassword!")
        page.get_by_role("button", name="Login").click()

        # Dashboard Check
        expect(page.locator("h2")).to_contain_text("Secure Area")
        print("First-Time User Task: SUCCESS")
        browser.close()

if __name__ == "__main__":
    run_first_time_user_test()
