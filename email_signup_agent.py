from playwright.sync_api import sync_playwright
import time

from credential_generators import generate_username, generate_password

# --------- Main Agent ---------

email_name = generate_username()
password = generate_password()

print("\n📧 GENERATED CREDENTIALS")
print("------------------------")
print(f"Email: {email_name}@gmail.com")
print(f"Password: {password}")

def signup_agent():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # Never time out on actions/navigations (so long manual steps don't abort)
        page.set_default_timeout(0)
        page.set_default_navigation_timeout(0)

                # Open Gmail signup page
        page.goto("https://accounts.google.com/signup")

                # ---- Fill basic signup info (first page) ----
        page.fill('input[name="firstName"]', "User")
        page.fill('input[name="lastName"]', "Agent")

                # Click first Next to go to DOB / account details page
        first_next = page.get_by_role("button", name="next")
        first_next.wait_for(state="visible")
        first_next.click()

                # Wait for the next page to load (DOB fields become visible)
        page.wait_for_load_state("networkidle")

                # ---- Birthday / gender section (second page, custom dropdowns) ----
        page.get_by_role("combobox", name="Month").click()
        page.get_by_role("option", name="January").click()

        page.get_by_label("Day").fill("5")
        page.get_by_label("Year").fill("2000")

                # Gender dropdown – use combobox role for uniqueness, then choose option
        page.get_by_role("combobox", name="Gender").click()
        page.get_by_role("option", name="Rather not say").click()

                # Click the Next button on the basic info page
        basic_next = page.get_by_role("button", name="Next")
        basic_next.wait_for(state="visible")
        basic_next.click()

                # Wait for the account credentials page to load
        page.wait_for_load_state("networkidle")


        if page.get_by_text("How you’ll sign in"):
                    # ---- Account credentials (username & password page) ----
            page.fill('input[name="Username"]', email_name)
            page.wait_for_load_state("networkidle")
                    
            if page.get_by_text("Create an email address"):
                    page.get_by_label("create your own email address").click()

            if page.get_by_text(""):

        

        # Log the error but do NOT close the browser/page
print("\n🚨 CAPTCHA / PHONE VERIFICATION")
print("👉 Complete the remaining steps manually in the browser")
print("Browser will stay open; close it manually when you're done.")

    # Keep script alive so Playwright does NOT close the page
try:
    while True:
        time.sleep(60)
except KeyboardInterrupt:
        pass