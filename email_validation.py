from playwright.sync_api import Page


def is_valid_email(email):
    """Return True if the given string looks like a valid email address."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return re.match(pattern, email) is not None

def test_PavanPractice(page:Page):
    page.locator("").to_be_visible()


if __name__ == "__main__":
    # Simple interactive test
    email = input("Enter an email address: ").strip()
    if is_valid_email(email):
        print(f"'{email}' is a valid email.")
    else:
        print(f"'{email}' is NOT a valid email.")