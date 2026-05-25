# DrissionPage Web Automation Testing Complete Guide

## Table of Contents
1. [DrissionPage Overview](#drissionpage-overview)
2. [Installation and Environment Configuration](#installation-and-environment-configuration)
3. [Core API Quick Reference](#core-api-quick-reference)
4. [Page Object Model in Practice](#page-object-model-in-practice)
5. [Common Web Feature Automation Patterns](#common-web-feature-automation-patterns)
6. [Advanced Techniques](#advanced-techniques)
7. [Complete Project Example](#complete-project-example)

---

## DrissionPage Overview

DrissionPage is a Python-based browser automation tool that combines browser control and data packet sending/receiving capabilities. Compared to Selenium, it is simpler, more efficient, and more stable.

### Core Advantages

| Feature | DrissionPage | Selenium |
|---------|-------------|----------|
| Installation Complexity | pip install only | Requires WebDriver |
| Element Locating | Supports CSS/XPath/text/attribute multi-mode | Primarily CSS/XPath |
| Execution Speed | Fast (direct CDP protocol) | Slower (WebDriver protocol) |
| Anti-detection | Strong (closer to real browser) | Weak (easily detected) |
| API Design | Simple and intuitive | More cumbersome |
| Multiple Tabs | Native support | Requires window handle switching |
| File Downloads | Auto-handles dialogs | Requires additional configuration |

### Two Modes

```python
# Mode 1: ChromiumPage - Browser mode (primarily used for UI automation testing)
from DrissionPage import ChromiumPage, ChromiumOptions
page = ChromiumPage()  # Automatically接管 or launches browser
page.get('https://example.com')

# Mode 2: SessionPage - Data packet mode (for API testing/data scraping)
from DrissionPage import SessionPage
session = SessionPage()
session.get('https://api.example.com/data')
```

---

## Installation and Environment Configuration

### Installation

```bash
# Install DrissionPage
pip install DrissionPage

# Install pytest (test runner)
pip install pytest pytest-html allure-pytest

# Install other common dependencies
pip install faker  # Test data generation
pip install pillow  # Screenshot processing
```

### Browser Configuration

```python
from DrissionPage import ChromiumPage, ChromiumOptions

# Basic configuration
co = ChromiumOptions()
co.set_browser_path('/path/to/chrome')  # Specify browser path (optional)
co.set_argument('--no-sandbox')          # Sandbox mode
co.set_argument('--disable-gpu')         # Disable GPU
co.set_argument('--lang=en-US')          # Language setting
co.headless()                            # Headless mode (CI environment)
co.set_argument('--window-size=1920,1080')  # Window size

# Auto-download Chrome (if not installed)
co.auto_port()  # Auto-assign port, supports multiple instances

page = ChromiumPage(co)
```

### Common Configuration Schemes

```python
# config.py - Test configuration file
import os
from DrissionPage import ChromiumOptions

class Config:
    # Application under test configuration
    BASE_URL = os.getenv("TEST_BASE_URL", "http://localhost:3000")
    TIMEOUT = 10  # Default timeout (seconds)

    # Test accounts
    ADMIN_USERNAME = os.getenv("ADMIN_USER", "admin")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASS", "admin123")
    TEST_USERNAME = os.getenv("TEST_USER", "testuser")
    TEST_PASSWORD = os.getenv("TEST_PASS", "test123")

    # Browser configuration
    @staticmethod
    def get_chromium_options():
        co = ChromiumOptions()
        co.set_argument('--no-sandbox')
        co.set_argument('--disable-gpu')
        co.set_argument('--disable-notifications')
        co.set_argument('--lang=en-US')

        # Use headless mode in CI environment
        if os.getenv("CI") == "true":
            co.headless()
            co.set_argument('--window-size=1920,1080')

        return co
```

---

## Core API Quick Reference

### Page Navigation

```python
page.get('https://example.com')       # Visit URL
page.get(url, retry=3, interval=2)    # Retry visit
page.back()                            # Go back
page.forward()                         # Go forward
page.refresh()                         # Refresh
page.url                               # Current URL
page.title                             # Page title
page.html                              # Page HTML source
```

### Element Locating

```python
# CSS selector (recommended, best performance)
el = page.ele('#username')             # ID selector
el = page.ele('.login-btn')            # Class selector
el = page.ele('css:input[type="email"]')  # Explicit CSS
el = page.ele('tag:input')             # Tag selector

# XPath
el = page.ele('xpath://button[@type="submit"]')
el = page.ele('//div[@class="container"]//span')

# Text locating (DrissionPage feature, very practical)
el = page.ele('text:Login')              # Exact text match
el = page.ele('text:Submit')             # Contains text
el = page.ele('@name=username')         # Attribute locating
el = page.ele('@type=submit')           # Attribute locating

# Combined locating
el = page.ele('css:.form-group').ele('tag:input')  # Find container first, then child element

# Find multiple elements
els = page.eles('css:.item')           # Return element list
els = page.eles('tag:li')              # All li elements

# Chained search
el = page.ele('.sidebar').ele('.menu').ele('text:Settings')

# Relative locating
el = page.ele('text:Username').next()     # Next sibling element
el = page.ele('text:Username').prev()     # Previous sibling element
el = page.ele('text:Username').parent()   # Parent element
el = page.ele('.form-group').child(0)     # First child element
```

### Element Interaction

```python
# Click
el.click()                    # Left click
el.click(by_js=True)          # JS click (use when element is obscured)
el.double_click()             # Double click
el.right_click()              # Right click

# Input
el.input('hello')             # Input text
el.input('hello', clear=True) # Clear then input
el.clear()                    # Clear input field

# Select (dropdown)
el.select('Option Text')       # Select by text
el.select(value='opt1')       # Select by value
el.select(index=2)            # Select by index

# File upload
el.input('/path/to/file')     # File input field directly set path

# Drag
el.drag(target_el)            # Drag to target element
el.drag(offset_x=100, offset_y=50)  # Drag by offset

# Scroll
el.scroll.to_see()            # Scroll to element visible
page.scroll.down(300)         # Scroll down 300 pixels
page.scroll.to_bottom()       # Scroll to bottom
page.scroll.to_top()          # Scroll to top
```

### Element Information Retrieval

```python
el.text                        # Element text content
el.inner_html                  # Element inner HTML
el.attr('class')               # Get attribute value
el.attrs                       # Get all attributes
el.value                       # Form element value
el.tag                         # Tag name
el.states.is_displayed         # Is visible
el.states.is_enabled           # Is enabled
el.states.is_checked           # Is checked (checkbox/radio)
el.rect.size                   # Element size
el.rect.location               # Element position
```

### Wait Mechanisms

```python
# Wait for element to appear
page.wait.ele_displayed('#result', timeout=10)

# Wait for element to disappear
page.wait.ele_hidden('.loading', timeout=10)

# Wait for text change
page.wait.text_change('.status', 'Complete', timeout=30)

# Wait for URL change
page.wait.url_change('dashboard', timeout=10)

# Wait for download to start
page.wait.download_begin()

# Fixed wait
page.wait(2)                   # Wait 2 seconds

# Element self-wait
el.wait.displayed(timeout=5)   # Wait for element visible
el.wait.hidden(timeout=5)      # Wait for element hidden
el.wait.deleted(timeout=5)     # Wait for element deleted
```

### Multiple Tabs and iframes

```python
# Multiple tabs
page.get_tabs()                # Get all tabs
page.to_tab(tab_id)            # Switch to specified tab
page.close_tab(tab_id)         # Close tab
page.new_tab(url)              # New tab

# iframe
frame = page.get_frame('#myframe')  # Enter iframe
frame.ele('#inner-btn').click()     # Operate within iframe
page.get_frame('main')              # Return to main frame
```

### Dialog Handling

```python
# Dialogs
page.handle_alert(accept=True)       # Accept alert
page.handle_alert(accept=False)      # Cancel confirm
page.handle_alert(accept=True, send='input text')  # Input and accept prompt

# Check for dialogs
page.wait.alert(timeout=2)
```

### Screenshots and Files

```python
# Screenshots
page.get_screenshot(path='screenshot.png')     # Full page screenshot
page.get_screenshot(path='shot.png', full_page=True)  # Full page screenshot (entire page)
el.get_screenshot(path='element.png')           # Element screenshot

# File download
page.download(url, path='./downloads/')
page.wait.download_begin(timeout=30)
```

---

## Page Object Model in Practice

### Complete BasePage Design

```python
# pages/base_page.py
from DrissionPage import ChromiumPage
from DrissionPage.errors import ElementNotFoundError, WaitTimeoutError
import time
import os
import logging

logger = logging.getLogger(__name__)


class BasePage:
    """Base class for all page objects"""

    # Properties that subclasses must define
    PAGE_URL = ""  # Page relative path, override in subclass

    def __init__(self, page: ChromiumPage):
        self.page = page
        self._screenshot_dir = "automation_tests/reports/screenshots"
        os.makedirs(self._screenshot_dir, exist_ok=True)

    # ==================== Navigation ====================

    def navigate_to(self, base_url):
        """Navigate to current page"""
        full_url = f"{base_url}{self.PAGE_URL}"
        logger.info(f"Navigating to: {full_url}")
        self.page.get(full_url)
        return self

    # ==================== Element Finding ====================

    def find_element(self, locator, timeout=10):
        """Find single element, return None if not found"""
        try:
            return self.page.ele(locator, timeout=timeout)
        except ElementNotFoundError:
            logger.warning(f"Element not found: {locator}")
            return None

    def find_elements(self, locator, timeout=10):
        """Find multiple elements"""
        return self.page.eles(locator, timeout=timeout)

    # ==================== Interaction Operations ====================

    def click_element(self, locator, timeout=10, by_js=False):
        """Click element"""
        el = self.find_element(locator, timeout)
        if el:
            if by_js:
                el.click(by_js=True)
            else:
                el.click()
            logger.info(f"Clicked element: {locator}")
            return True
        logger.error(f"Click failed, element not found: {locator}")
        return False

    def input_text(self, locator, text, clear_first=True, timeout=10):
        """Input text"""
        el = self.find_element(locator, timeout)
        if el:
            if clear_first:
                el.clear()
            el.input(text)
            logger.info(f"Input text to {locator}: {text}")
            return True
        logger.error(f"Input failed, element not found: {locator}")
        return False

    def select_by_text(self, locator, text, timeout=10):
        """Select dropdown option by text"""
        el = self.find_element(locator, timeout)
        if el:
            el.select(text=text)
            return True
        return False

    def upload_file(self, locator, file_path, timeout=10):
        """Upload file"""
        el = self.find_element(locator, timeout)
        if el:
            el.input(file_path)
            return True
        return False

    # ==================== Verification Methods ====================

    def is_element_visible(self, locator, timeout=10):
        """Check if element is visible"""
        try:
            el = self.page.ele(locator, timeout=timeout)
            return el is not None and el.states.is_displayed
        except (ElementNotFoundError, WaitTimeoutError):
            return False

    def is_text_on_page(self, text):
        """Check if text appears on page"""
        return text in self.page.html

    def wait_for_element_visible(self, locator, timeout=10):
        """Wait for element to be visible"""
        try:
            return self.page.wait.ele_displayed(locator, timeout=timeout)
        except WaitTimeoutError:
            logger.error(f"Wait for element timed out: {locator}")
            return False

    def wait_for_text(self, text, timeout=10):
        """Wait for text to appear"""
        end_time = time.time() + timeout
        while time.time() < end_time:
            if text in self.page.html:
                return True
            time.sleep(0.5)
        return False

    # ==================== Screenshots ====================

    def take_screenshot(self, name):
        """Save screenshot"""
        path = os.path.join(self._screenshot_dir, f"{name}.png")
        self.page.get_screenshot(path)
        logger.info(f"Screenshot saved: {path}")
        return path

    # ==================== Page Information ====================

    def get_current_url(self):
        return self.page.url

    def get_page_title(self):
        return self.page.title

    def is_on_page(self, url_fragment=None, title_fragment=None):
        """Verify if on current page"""
        if url_fragment and url_fragment not in self.page.url:
            return False
        if title_fragment and title_fragment not in self.page.title:
            return False
        return True
```

### Typical Page Object Examples

```python
# pages/home_page.py
class HomePage(BasePage):
    PAGE_URL = "/"

    # --- Locators ---
    NAV_MENU = 'css:.nav-menu'
    SEARCH_INPUT = 'css:#search-input'
    SEARCH_BUTTON = 'css:.search-btn'
    USER_MENU = 'css:.user-avatar'
    LOGIN_LINK = 'text:Login'
    LOGOUT_BUTTON = 'text:Logout'
    NOTIFICATION_BELL = 'css:.notification-bell'
    SIDEBAR_TOGGLE = 'css:.sidebar-toggle'

    # --- Operations ---
    def search(self, keyword):
        self.input_text(self.SEARCH_INPUT, keyword)
        self.click_element(self.SEARCH_BUTTON)
        return self

    def open_login_page(self):
        self.click_element(self.LOGIN_LINK)
        from pages.login_page import LoginPage
        return LoginPage(self.page)

    def open_user_menu(self):
        self.click_element(self.USER_MENU)
        return self

    def logout(self):
        self.open_user_menu()
        self.click_element(self.LOGOUT_BUTTON)
        return self

    # --- Verification ---
    def is_logged_in(self):
        return self.is_element_visible(self.USER_MENU)

    def has_search_results(self):
        return self.is_element_visible('css:.search-results')


# pages/user_profile_page.py
class UserProfilePage(BasePage):
    PAGE_URL = "/profile"

    # --- Locators ---
    USERNAME_DISPLAY = 'css:.username'
    EMAIL_INPUT = 'css:#email'
    PHONE_INPUT = 'css:#phone'
    AVATAR_UPLOAD = 'css:#avatar-upload'
    SAVE_BUTTON = 'css:.save-btn'
    CHANGE_PASSWORD_LINK = 'text:Change Password'
    SUCCESS_TOAST = 'css:.toast-success'
    ERROR_TOAST = 'css:.toast-error'

    # --- Operations ---
    def update_email(self, new_email):
        self.input_text(self.EMAIL_INPUT, new_email)
        self.click_element(self.SAVE_BUTTON)
        return self

    def update_phone(self, new_phone):
        self.input_text(self.PHONE_INPUT, new_phone)
        self.click_element(self.SAVE_BUTTON)
        return self

    def upload_avatar(self, file_path):
        self.upload_file(self.AVATAR_UPLOAD, file_path)
        return self

    # --- Verification ---
    def get_username(self):
        el = self.find_element(self.USERNAME_DISPLAY)
        return el.text if el else ""

    def is_save_successful(self):
        return self.is_element_visible(self.SUCCESS_TOAST, timeout=5)

    def has_error(self):
        return self.is_element_visible(self.ERROR_TOAST, timeout=5)
```

---

## Common Web Feature Automation Patterns

### 1. Login/Authentication Flow

```python
# tests/test_auth.py
import pytest
from pages.login_page import LoginPage
from pages.home_page import HomePage

class TestAuthentication:
    """Authentication feature automation tests"""

    def test_login_success(self, browser, base_url):
        """Normal login"""
        login_page = LoginPage(browser)
        login_page.navigate_to(base_url)
        home_page = login_page.login("admin", "admin123")

        assert home_page.is_logged_in(), "User menu should be displayed after login"
        assert home_page.is_on_page(url_fragment="/"), "Should redirect to homepage after login"

    def test_login_wrong_password(self, browser, base_url):
        """Wrong password"""
        login_page = LoginPage(browser)
        login_page.navigate_to(base_url)
        login_page.login("admin", "wrongpassword")

        assert login_page.has_error_message(), "Error message should be displayed"
        assert "password" in login_page.get_error_text().lower() or "error" in login_page.get_error_text().lower()

    def test_login_empty_fields(self, browser, base_url):
        """Empty field submission"""
        login_page = LoginPage(browser)
        login_page.navigate_to(base_url)
        login_page.click_login()

        assert login_page.has_error_message(), "Validation error should be displayed"

    def test_login_sql_injection(self, browser, base_url):
        """SQL injection attempt"""
        login_page = LoginPage(browser)
        login_page.navigate_to(base_url)
        login_page.login("' OR 1=1 --", "anything")

        # Should not successfully log in
        assert not HomePage(browser).is_logged_in(), "SQL injection should not bypass authentication"

    def test_logout(self, browser, base_url):
        """Logout"""
        login_page = LoginPage(browser)
        login_page.navigate_to(base_url)
        home_page = login_page.login("admin", "admin123")
        home_page.logout()

        assert not home_page.is_logged_in(), "User menu should not be displayed after logout"
```

### 2. Form CRUD Operations

```python
# tests/test_crud.py
class TestUserManagement:
    """User management CRUD automation tests"""

    def test_create_user(self, browser, base_url):
        """Create user"""
        # Navigate to user management page
        user_page = UserListPage(browser).navigate_to(base_url)
        create_page = user_page.click_create()

        # Fill form
        create_page.fill_username("newuser")
        create_page.fill_email("new@example.com")
        create_page.fill_password("StrongPass123!")
        create_page.select_role("editor")
        create_page.click_submit()

        # Verify
        assert user_page.is_user_in_list("newuser"), "New user should appear in list"

    def test_edit_user(self, browser, base_url):
        """Edit user"""
        user_page = UserListPage(browser).navigate_to(base_url)
        edit_page = user_page.click_edit_user("testuser")

        edit_page.fill_email("updated@example.com")
        edit_page.click_submit()

        assert user_page.is_save_successful()

    def test_delete_user(self, browser, base_url):
        """Delete user"""
        user_page = UserListPage(browser).navigate_to(base_url)
        user_page.click_delete_user("testuser")

        # Handle confirmation dialog
        browser.handle_alert(accept=True)

        assert not user_page.is_user_in_list("testuser"), "Deleted user should not be in list"

    def test_search_user(self, browser, base_url):
        """Search user"""
        user_page = UserListPage(browser).navigate_to(base_url)
        user_page.search("admin")

        results = user_page.get_user_list()
        assert all("admin" in r.lower() for r in results), "Search results should contain keyword"
```

### 3. Form Validation Testing

```python
# tests/test_form_validation.py
class TestFormValidation:
    """Form validation automation tests"""

    def test_required_fields(self, browser, base_url):
        """Required field validation"""
        page = RegistrationPage(browser).navigate_to(base_url)
        page.click_submit()  # Submit without filling any fields

        errors = page.get_validation_errors()
        assert len(errors) > 0, "Validation errors should be displayed"
        assert any("required" in e.lower() for e in errors)

    def test_email_format_validation(self, browser, base_url):
        """Email format validation"""
        page = RegistrationPage(browser).navigate_to(base_url)
        invalid_emails = ["abc", "abc@", "@example.com", "abc@.com"]

        for email in invalid_emails:
            page.fill_email(email)
            page.click_submit()
            assert page.has_email_error(), f"Email {email} should show format error"

    def test_password_strength(self, browser, base_url):
        """Password strength validation"""
        page = RegistrationPage(browser).navigate_to(base_url)
        weak_passwords = ["123", "abc", "password"]

        for pwd in weak_passwords:
            page.fill_password(pwd)
            assert page.has_password_strength_error(), f"Password {pwd} should show insufficient strength"

    def test_max_length_validation(self, browser, base_url):
        """Max length validation"""
        page = RegistrationPage(browser).navigate_to(base_url)
        long_text = "a" * 300

        page.fill_username(long_text)
        page.click_submit()

        assert page.has_max_length_error(), "Max length error should be displayed"
```

### 4. Search and Filtering

```python
# tests/test_search.py
class TestSearchAndFilter:
    """Search and filtering automation tests"""

    def test_keyword_search(self, browser, base_url):
        """Keyword search"""
        page = SearchPage(browser).navigate_to(base_url)
        page.search("test keyword")

        assert page.has_results(), "Search results should be displayed"
        assert page.get_result_count() > 0

    def test_filter_combination(self, browser, base_url):
        """Filter combination"""
        page = SearchPage(browser).navigate_to(base_url)
        page.apply_filter(category="electronics", price_range="100-500")
        page.search("")

        results = page.get_results()
        assert all(page.is_in_category(r, "electronics") for r in results)

    def test_sort_functionality(self, browser, base_url):
        """Sort functionality"""
        page = SearchPage(browser).navigate_to(base_url)
        page.search("test")
        page.sort_by("price_asc")

        prices = page.get_result_prices()
        assert prices == sorted(prices), "Results should be sorted by price ascending"

    def test_pagination(self, browser, base_url):
        """Pagination"""
        page = SearchPage(browser).navigate_to(base_url)
        page.search("test")

        first_page_items = page.get_result_items()
        page.go_to_page(2)

        second_page_items = page.get_result_items()
        assert first_page_items != second_page_items, "Page 2 should show different items"
```

### 5. File Upload and Download

```python
# tests/test_file_operations.py
class TestFileOperations:
    """File operation automation tests"""

    def test_file_upload(self, browser, base_url):
        """File upload"""
        page = UploadPage(browser).navigate_to(base_url)
        page.upload_file("/path/to/test_file.pdf")

        assert page.is_upload_successful(), "Upload should succeed"
        assert page.get_uploaded_filename() == "test_file.pdf"

    def test_file_type_restriction(self, browser, base_url):
        """File type restriction"""
        page = UploadPage(browser).navigate_to(base_url)
        page.upload_file("/path/to/test.exe")

        assert page.has_file_type_error(), "Unsupported file type error should be displayed"

    def test_file_size_limit(self, browser, base_url):
        """File size limit"""
        page = UploadPage(browser).navigate_to(base_url)
        page.upload_file("/path/to/large_file.zip")

        assert page.has_file_size_error(), "File size exceeds limit error should be displayed"

    def test_file_download(self, browser, base_url):
        """File download"""
        page = DownloadPage(browser).navigate_to(base_url)
        page.click_download()

        browser.wait.download_begin(timeout=30)
        assert page.is_download_complete(), "Download should complete"
```

### 6. Dialog and Modal Handling

```python
# tests/test_dialogs.py
class TestDialogs:
    """Dialog and modal automation tests"""

    def test_confirm_dialog_accept(self, browser, base_url):
        """Accept confirm dialog"""
        page = DataPage(browser).navigate_to(base_url)
        page.click_delete()

        browser.handle_alert(accept=True)

        assert page.is_item_deleted(), "Item should be deleted after accepting dialog"

    def test_confirm_dialog_cancel(self, browser, base_url):
        """Cancel confirm dialog"""
        page = DataPage(browser).navigate_to(base_url)
        page.click_delete()

        browser.handle_alert(accept=False)

        assert not page.is_item_deleted(), "Item should not be deleted after canceling dialog"

    def test_modal_open_close(self, browser, base_url):
        """Modal open and close"""
        page = HomePage(browser).navigate_to(base_url)
        page.open_settings_modal()

        assert page.is_modal_visible(), "Modal should be visible"

        page.close_modal()
        assert not page.is_modal_visible(), "Modal should be hidden after closing"

    def test_prompt_dialog_input(self, browser, base_url):
        """Prompt dialog input"""
        page = DataPage(browser).navigate_to(base_url)
        page.click_rename()

        browser.handle_alert(accept=True, send='New Name')

        assert page.get_item_name() == "New Name", "Item name should be updated"
```

---

## Advanced Techniques

### 1. Handling Dynamic Content

```python
class DynamicContentPage(BasePage):
    """Page object for handling dynamic content"""

    def wait_for_ajax_complete(self):
        """Wait for AJAX requests to complete"""
        self.page.wait.doc_loaded()
        # Alternatively, wait for a specific loading indicator to disappear
        self.page.wait.ele_hidden('.loading-spinner', timeout=15)

    def wait_for_table_refresh(self, expected_rows=None):
        """Wait for table data refresh"""
        if expected_rows:
            self.page.wait.ele_loaded(f'css:table tr:nth-child({expected_rows})', timeout=10)
        else:
            self.page.wait(1)  # Brief wait

    def handle_infinite_scroll(self, max_scrolls=10):
        """Handle infinite scroll loading"""
        last_height = self.page.run_js('return document.body.scrollHeight')
        scroll_count = 0

        while scroll_count < max_scrolls:
            self.page.scroll.to_bottom()
            self.page.wait(2)

            new_height = self.page.run_js('return document.body.scrollHeight')
            if new_height == last_height:
                break
            last_height = new_height
            scroll_count += 1
```

### 2. Multi-window and Multi-tab Management

```python
class MultiWindowHelper:
    """Multi-window/multi-tab helper"""

    def __init__(self, page: ChromiumPage):
        self.page = page

    def switch_to_new_tab(self):
        """Switch to the most recently opened tab"""
        tabs = self.page.get_tabs()
        if len(tabs) > 1:
            self.page.to_tab(tabs[-1])
        return self

    def close_current_tab_and_switch_back(self):
        """Close current tab and switch back to previous"""
        tabs = self.page.get_tabs()
        if len(tabs) > 1:
            self.page.close_tab(tabs[-1])
            self.page.to_tab(tabs[0])
        return self

    def get_tab_count(self):
        """Get current tab count"""
        return len(self.page.get_tabs())
```

### 3. Screenshot and Evidence Collection

```python
class ScreenshotHelper:
    """Screenshot and evidence collection helper"""

    def __init__(self, page: ChromiumPage, output_dir="automation_tests/reports/screenshots"):
        self.page = page
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def capture_step_evidence(self, test_name, step_name):
        """Capture step evidence screenshot"""
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"{test_name}_{step_name}_{timestamp}.png"
        path = os.path.join(self.output_dir, filename)
        self.page.get_screenshot(path)
        return path

    def capture_element_screenshot(self, locator, name):
        """Capture individual element screenshot"""
        el = self.page.ele(locator)
        if el:
            path = os.path.join(self.output_dir, f"element_{name}.png")
            el.get_screenshot(path)
            return path
        return None

    def capture_full_page(self, name):
        """Capture full page screenshot (including scrollable content)"""
        path = os.path.join(self.output_dir, f"fullpage_{name}.png")
        self.page.get_screenshot(path, full_page=True)
        return path
```

### 4. Test Data Management

```python
# utils/data_generator.py
from faker import Faker
import random
import string

fake = Faker()

class TestDataGenerator:
    """Test data generator"""

    @staticmethod
    def random_username():
        return f"user_{fake.user_name()}_{random.randint(1000, 9999)}"

    @staticmethod
    def random_email():
        return fake.email()

    @staticmethod
    def random_password(length=12):
        chars = string.ascii_letters + string.digits + "!@#$%"
        return ''.join(random.choice(chars) for _ in range(length))

    @staticmethod
    def random_phone():
        return fake.phone_number()

    @staticmethod
    def random_url():
        return fake.url()

    @staticmethod
    def random_text(max_length=200):
        return fake.text(max_nb_chars=max_length)

    @staticmethod
    def random_date():
        return fake.date()

    @staticmethod
    def random_number(min_val=1, max_val=1000):
        return random.randint(min_val, max_val)
```

---

## Complete Project Example

### conftest.py Configuration

```python
# conftest.py
import pytest
import os
from DrissionPage import ChromiumPage, ChromiumOptions


@pytest.fixture(scope="session")
def browser():
    """Browser session fixture, shared across entire test session"""
    co = ChromiumOptions()
    co.set_argument('--no-sandbox')
    co.set_argument('--disable-gpu')
    co.set_argument('--disable-notifications')

    if os.getenv("CI") == "true":
        co.headless()
        co.set_argument('--window-size=1920,1080')

    page = ChromiumPage(co)
    yield page
    page.quit()


@pytest.fixture(scope="session")
def base_url():
    """Application base URL"""
    return os.getenv("TEST_BASE_URL", "http://localhost:3000")


@pytest.fixture(autouse=True)
def screenshot_on_failure(request, browser):
    """Automatically capture screenshot on test failure"""
    yield
    if hasattr(request.node, 'rep_call') and request.node.rep_call.failed:
        test_name = request.node.name
        screenshot_dir = "automation_tests/reports/screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)
        path = os.path.join(screenshot_dir, f"FAIL_{test_name}.png")
        browser.get_screenshot(path)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook for capturing test results"""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
```

### Complete Test Suite Example

```python
# tests/test_e2e_user_journey.py
import pytest
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.user_profile_page import UserProfilePage
from pages.settings_page import SettingsPage


class TestUserJourney:
    """End-to-end user journey tests"""

    def test_complete_user_journey(self, browser, base_url):
        """Complete user journey: Login -> Browse -> Edit Profile -> Logout"""
        # Step 1: Login
        login_page = LoginPage(browser)
        login_page.navigate_to(base_url)
        home_page = login_page.login("testuser", "testpass123")

        assert home_page.is_logged_in(), "Should be logged in"

        # Step 2: Browse homepage
        assert home_page.is_on_page(url_fragment="/"), "Should be on homepage"

        # Step 3: Navigate to profile
        profile_page = home_page.open_user_profile()
        assert profile_page.is_on_page(url_fragment="/profile"), "Should be on profile page"

        # Step 4: Edit profile
        profile_page.update_email("newemail@example.com")
        assert profile_page.is_save_successful(), "Profile update should succeed"

        # Step 5: Navigate to settings
        settings_page = profile_page.open_settings()
        assert settings_page.is_on_page(url_fragment="/settings"), "Should be on settings page"

        # Step 6: Logout
        home_page = settings_page.logout()
        assert not home_page.is_logged_in(), "Should be logged out"


class TestAdminOperations:
    """Admin operations tests"""

    def test_admin_can_manage_users(self, browser, base_url):
        """Admin can manage users"""
        # Login as admin
        login_page = LoginPage(browser)
        login_page.navigate_to(base_url)
        home_page = login_page.login("admin", "admin123")

        # Navigate to user management
        admin_page = home_page.open_admin_panel()
        assert admin_page.is_on_page(url_fragment="/admin"), "Should be on admin page"

        # Create new user
        create_page = admin_page.click_create_user()
        create_page.fill_username("newuser")
        create_page.fill_email("new@example.com")
        create_page.fill_password("StrongPass123!")
        create_page.select_role("editor")
        create_page.click_submit()

        # Verify user created
        assert admin_page.is_user_in_list("newuser"), "New user should be in list"

        # Delete user
        admin_page.click_delete_user("newuser")
        browser.handle_alert(accept=True)

        assert not admin_page.is_user_in_list("newuser"), "Deleted user should not be in list"
```

### pytest Configuration File

```ini
# pytest.ini
[pytest]
testpaths = automation_tests/tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts =
    -v
    --tb=short
    --alluredir=automation_tests/reports/allure-results
markers =
    smoke: Smoke tests
    regression: Regression tests
    e2e: End-to-end tests
    slow: Slow tests
    auth: Authentication-related tests
    crud: CRUD operation tests
    form: Form-related tests
```

### Running Tests

```bash
# Run all tests
cd automation_tests
pytest

# Run specific test file
pytest tests/test_login.py

# Run specific test class
pytest tests/test_login.py::TestAuthentication

# Run specific test method
pytest tests/test_login.py::TestAuthentication::test_login_success

# Run with markers
pytest -m smoke
pytest -m "auth and not slow"

# Generate Allure report
pytest --alluredir=reports/allure-results
allure serve reports/allure-results

# Run with coverage
pytest --cov=pages --cov=utils --cov-report=html
```
