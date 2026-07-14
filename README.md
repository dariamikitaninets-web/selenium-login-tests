English | [Polski](README_PL.md) | [Français](README_FR.md)

# Selenium Login Tests

[![python-app](https://github.com/dariamikitaninets-web/selenium-login-tests/actions/workflows/python-app.yml/badge.svg)](https://github.com/dariamikitaninets-web/selenium-login-tests/actions/workflows/python-app.yml)

Automated UI tests for the login form available on **The Internet** demo application. The project uses Python, Selenium WebDriver, and pytest to validate successful and unsuccessful authentication scenarios in a headless Chrome browser.

## Project purpose

The project was created to practise and demonstrate:

- browser-based UI test automation with Selenium WebDriver;
- locating and interacting with form elements;
- positive and negative authentication testing;
- pytest fixtures for browser setup and teardown;
- explicit and implicit waits;
- assertion of user-facing messages and navigation results;
- automatic browser driver management with Selenium Manager;
- headless test execution in a CI environment;
- dependency management with `requirements.txt`;
- automated execution with GitHub Actions.

## Application under test

The tests use the public login form:

[The Internet — Form Authentication](https://the-internet.herokuapp.com/login)

The application provides public demonstration credentials:

```text
Username: tomsmith
Password: SuperSecretPassword!
```

These credentials belong to the demo application and are not private secrets.

## Test coverage

The project contains **2 automated UI tests**, covering both authentication outcomes required by the assignment.

| Test | Test data | Expected result | Assertions |
|---|---|---|---|
| `test_successful_login` | Valid username and password | The user is authenticated and redirected to the secure area | Success message is displayed and the current URL contains `/secure` |
| `test_unsuccessful_login` | Invalid username and password | Authentication is rejected and the user remains on the login page | Invalid username message is displayed and the current URL contains `/login` |

## Test flow

Each test follows the same core workflow:

1. Open the login page.
2. Clear the username and password fields.
3. Enter the selected credentials.
4. Submit the form.
5. Wait until the result message is visible.
6. Verify the message displayed to the user.
7. Verify the resulting browser URL.

The repeated login actions are extracted into the `_login()` helper function.

## Browser configuration

The `driver` pytest fixture creates a Chrome WebDriver instance with the following options:

```text
--headless=new
--no-sandbox
--disable-dev-shm-usage
```

This configuration allows the tests to run without a visible browser window and supports execution on Linux-based CI runners.

Selenium Manager, included in modern Selenium versions, resolves the compatible browser driver automatically. No manually downloaded ChromeDriver path is required.

The fixture also:

- sets an implicit wait;
- provides the driver to each test;
- closes the browser with `driver.quit()` after test execution.

An explicit `WebDriverWait` is used for the authentication result message.

## Technology stack

- Python
- Selenium WebDriver
- Pytest
- Chrome
- Selenium Manager
- Git and GitHub
- GitHub Actions

## Project structure

```text
selenium-login-tests/
├── .github/
│   └── workflows/
│       └── python-app.yml
├── .gitignore
├── requirements.txt
├── test_form.py
├── README.md
├── README_PL.md
└── README_FR.md
```

### Main files

- `test_form.py` — browser fixture, reusable login helper, and two authentication tests.
- `requirements.txt` — pinned Python dependencies required by the project.
- `.github/workflows/python-app.yml` — CI workflow that installs dependencies and runs pytest.
- `.gitignore` — excludes local virtual environments, Python cache files, pytest cache, and macOS metadata.

## Requirements

- Python 3.10 or newer
- Google Chrome
- Internet access to the public test application

A separate ChromeDriver installation is normally not required because Selenium Manager handles driver discovery and setup.

## Installation

Clone the repository:

```bash
git clone https://github.com/dariamikitaninets-web/selenium-login-tests.git
cd selenium-login-tests
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

Install the dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Running the tests

Run the complete test suite:

```bash
pytest -q
```

Run the successful login scenario only:

```bash
pytest -q test_form.py::test_successful_login
```

Run the unsuccessful login scenario only:

```bash
pytest -q test_form.py::test_unsuccessful_login
```

Run with more detailed output:

```bash
pytest -v
```

## Continuous Integration

The `python-app` workflow is triggered automatically by:

- every push;
- every pull request.

The workflow:

1. checks out the repository;
2. configures Python 3.11;
3. upgrades pip;
4. installs dependencies from `requirements.txt`;
5. runs the test suite with `pytest -q`.

The tests execute in headless Chrome on an `ubuntu-latest` GitHub-hosted runner.

[View GitHub Actions runs](https://github.com/dariamikitaninets-web/selenium-login-tests/actions)

## Assignment compliance

| Requirement | Implementation |
|---|---|
| Successful login test | `test_successful_login` |
| Unsuccessful login test | `test_unsuccessful_login` |
| Pytest `driver` fixture | Implemented |
| Headless browser configuration | Implemented |
| Selenium Manager | Used through `webdriver.Chrome(options=options)` |
| Result assertions | Message and URL assertions in both tests |
| `requirements.txt` | Included |
| Public GitHub repository | Available |
| GitHub Actions CI | Configured and passing |

## Skills demonstrated

- automated functional UI testing;
- positive and negative test scenario design;
- browser setup and teardown with pytest fixtures;
- interaction with input fields and buttons;
- element location using ID and CSS selectors;
- synchronization with implicit and explicit waits;
- validation of UI messages and redirection;
- headless browser execution;
- Selenium Manager usage;
- CI configuration for browser tests;
- dependency and repository management.

## Limitations and possible extensions

The current scope intentionally follows the assignment and covers two basic authentication scenarios in Chrome.

Possible future extensions include:

- parameterized invalid credential combinations;
- empty-field and boundary-value scenarios;
- Page Object Model implementation;
- cross-browser execution;
- screenshots and browser logs on failure;
- test reporting with Allure;
- configurable base URL and credentials;
- linting and automated code-quality checks.

The test suite depends on the availability and behaviour of the external demo application.

## Author

**Daria Mikitaninets**

QA portfolio project focused on Selenium UI automation and Continuous Integration.
