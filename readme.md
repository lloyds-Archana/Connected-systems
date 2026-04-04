# Setup Instructions

# Tech Stack
    UI Automation -> Playwright
    API Testing -> Requests
    BDD -> Behave
    Reporting -> Allure
    Retry -> Tenacity
    Language -> Python

# Prerequisites
    - Python 3.9+
    - Node.js 16+ (for playwright browsers)
    - Mac/Linux/Windows

# Check SSL on MACOS 
    On MAC by default python uses LibreSSL, which is incompatible 
    Verify using -> 
    python3 -c "import ssl; print(ssl.OPENSSL_VERSION)"
    
    If you see OpenSSL 3.x.x then fine or else follow below steps

    1. Install homebrew 
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"  

    2. Install OpenSSL
        brew install openssl@3

    3. Install Python linked with OpenSSL
        brew install python

    4. Verify now
        python3 -c "import ssl;
        print(ssl.OPENSSL_VERSION)

# Installation

    1. Clone repo

    2. Create a '.env' file in root directory
        Set your credentials as your requirement:
        SAUCE_USERNAME=standard_user
        SAUCE_PASSWORD=secret_sauce
        WRONG_SAUCE_USERNAME=wrong_user
        WRONG_SAUCE_PASSWORD=wronmg_sauce

        BASE_URL_SAUCEDEMO= https://www.saucedemo.com
        BASE_URL_API=https://petstore.swagger.io/v2

    2. Create virtual environment
        python3 -m venv .venv
        source .venv/bin/activate

    3. Install dependencies
        pip install -r requirements.txt

    4. Install Playwright browsers
        python3 -m playwright install

    5. Install Allure (Mac)
        brew install allure

# Run test
    behave

# Run with allure report
    behave -f allure_behave.formatter:AllureFormatter -o reports/allure-results   

# Open allure report dashboard
    allure serve reports/allure-results

# Screenshots on failure 
    screenshots are automatically captured for failed steps and attached to allure reports.