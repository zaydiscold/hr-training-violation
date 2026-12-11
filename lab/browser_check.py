"""Optional: install Python Playwright and Chrome, then run python3 lab/browser_check.py.
Alternatively install Playwright Chromium and pass --bundled. Uses a new temporary profile.
"""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--bundled', action='store_true')
args = parser.parse_args()
with sync_playwright() as p:
    browser = p.chromium.launch(**({} if args.bundled else {'channel': 'chrome'}))
    page = browser.new_page()
    page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
    button = lambda name: page.get_by_role('button', name=name, exact=True)
    probe = (Path(__file__).resolve().parents[1] / 'skills/course-player-navigation/scripts/inspect-controls.js').read_text()
    inventory = page.evaluate(probe)
    assert inventory['dialogCount'] == 0 and inventory['hiddenControls'] >= 1
    expect(button('Next')).to_have_count(1)
    expect(button('Next')).to_be_disabled()
    button('Read instructions').click()
    expect(page.get_by_role('dialog')).to_be_visible()
    inventory = page.evaluate(probe)
    assert inventory['dialogCount'] == 1 and inventory['enabledVisibleControls'] == 1
    page.get_by_role('dialog').get_by_role('button', name='Close').click()
    expect(page.get_by_role('dialog')).to_have_count(0)
    button('Valley fold').click(); button('Valley fold').click()
    expect(page.get_by_role('status')).to_have_text('1 of 2 inspected')
    expect(button('Next')).to_be_disabled()
    button('Mountain fold').click(); expect(button('Next')).to_be_enabled(); button('Next').click()
    expect(button('Finish')).to_be_disabled()
    button('Explore optional notes').click(); expect(page.get_by_role('heading', name='Optional notes')).to_be_visible()
    button('Return').click(); expect(button('Finish')).to_be_enabled(); button('Finish').click()
    expect(page.get_by_role('heading', name='Lesson finished')).to_be_visible()
    expect(page.locator('#record')).to_be_hidden()
    button('Exit to transcript').click(); expect(page.locator('#status')).to_have_text('In progress')
    expect(page.locator('#status')).to_have_text('Completed')
    browser.close()
print('PASS: modal, hidden duplicate, required panels, timer, optional return, finish, transcript update')
