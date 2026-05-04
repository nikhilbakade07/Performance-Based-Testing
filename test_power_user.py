from playwright.sync_api import sync_playwright, expect

def run_power_user_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # 1. Fast Login (Experienced User)
        page.goto("https://saucedemo.com")
        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.press("#password", "Enter")  # Instant action

        # 2. Challenge Twist: Rapid actions (No delays)
        print("Executing Power User Challenge: Rapid-fire interactions...")

        # Add multiple items to cart quickly
        items_to_add = ["sauce-labs-backpack", "sauce-labs-bike-light", "sauce-labs-bolt-t-shirt"]
        for item in items_to_add:
            page.click(f"[data-test='add-to-cart-{item}']", no_wait_after=True)

        # 3. Cart State Management
        page.click(".shopping_cart_link")

        # Verify cart count
        cart_badge = page.locator(".shopping_cart_badge")
        expect(cart_badge).to_have_text("3")

        # Remove 1 item
        page.click("[data-test='remove-sauce-labs-backpack']")

        # Validate cart updates correctly instantly
        expect(cart_badge).to_have_text("2")
        print("State Management Check: Cart updated correctly.")

        # 4. Fast Checkout
        page.click("[data-test='checkout']")
        page.fill("[data-test='firstName']", "Power")
        page.fill("[data-test='lastName']", "User")
        page.fill("[data-test='postalCode']", "12345")
        page.click("[data-test='continue']")
        page.click("[data-test='finish']")

        # Final Validation
        expect(page.locator(".complete-header")).to_contain_text("Thank you")
        print("Power User Task: SUCCESS")

        browser.close()


if __name__ == "__main__":
    run_power_user_test()
