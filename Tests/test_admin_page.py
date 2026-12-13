from playwright.sync_api import Playwright, expect
from Pages.AdminPage import AdminPage
import pytest


@pytest.mark.sanity
@pytest.mark.regression
def test_create_and_delete_data(page):
    ap = AdminPage(page)
    ap.admin_page()
    urole = ap.select_user_role()
    srole = ap.select_status()
    ap.create_admin_data(urole, srole, ap.pw)
    ap.enter_user_name()
    ap.click_search()
    ap.delete_item()
    expect(ap.no_records_found).to_be_visible()

def test_add_page_error_messages(page):
    ap = AdminPage(page)
    ap.admin_page()
    ap.click_add_button()
    ap.click_save_button1()
    expect(ap.error_user_role).to_be_visible(timeout=10000)
    expect(ap.error_employee).to_be_visible(timeout=10000)
    expect(ap.error_status).to_be_visible(timeout=10000)
    expect(ap.error_username).to_be_visible(timeout=10000)
    expect(ap.error_password).to_be_visible(timeout=10000)
    expect(ap.error_cnfpassword).to_be_visible(timeout=10000)

def test_password_error_message(page):
    ap = AdminPage(page)
    ap.admin_page()
    ap.click_add_button()
    ap.enter_password('dummy')
    expect(ap.error_password_7_char).to_be_visible()
    ap.enter_confirm_password(ap.pw)
    expect(ap.error_cnfpassword).to_be_visible()
    ap.enter_password('dummypassword')
    expect(ap.error_password_min_one_number).to_be_visible()


def test_edit_user(page):
    ap = AdminPage(page)
    ap.admin_page()
    urole = ap.select_user_role()
    srole = ap.select_status()
    ap.create_admin_data(urole, srole, ap.pw)
    ap.enter_user_name()
    ap.click_search()
    ap.edit_user(ap.pw)
    ap.enter_user_name()
    ap.click_search()
    ap.delete_item()

def test_username_error_message(page):
    ap = AdminPage(page)
    ap.admin_page()
    urole = ap.select_user_role()
    srole = ap.select_status()
    ap.create_admin_data(urole, srole, ap.pw)
    ap.click_add_button()
    ap.enter_user_name()
    expect(ap.error_username_already_exists).to_be_visible()
    ap.click_cancel_button()
    ap.enter_user_name()
    ap.click_search()
    ap.delete_item()
    expect(ap.no_records_found).to_be_visible()


# @pytest.mark.regression
@pytest.mark.parametrize('option' , ['Admin', 'ESS', 'Enabled', 'Disabled'])
def test_search_by_user_name_status_role(page, option):
    ap = AdminPage(page)
    ap.admin_page()
    ap.select_userrole_and_status(option)
    ap.click_search()