from playwright.sync_api import sync_playwright
import os
from datetime import datetime

def before_all(context):
    context.playwright = sync_playwright().start()
    context.browser = context.playwright.chromium.launch(headless=False,slow_mo=2000)

def before_scenario(context, scenario):
    context.page = context.browser.new_page()


def after_scenario(context, scenario):
    context.page.close()

def after_all(context):
    context.browser.close()
    context.playwright.stop()
    
def after_step(context, step):
    if step.status == "failed":
        if hasattr(context, 'page'):
            screenshot_dir = "screenshots"
            os.makedirs(screenshot_dir, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = os.path.join(screenshot_dir, f"{step.name}_{timestamp}.png")
            context.page.screenshot(path=screenshot_path)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"Step failed at {timestamp}: {step.name}")
        print(f"file saved: {screenshot_path}")
