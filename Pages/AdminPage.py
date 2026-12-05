from playwright.sync_api import Page
from DataDriven.faker_data import FakeData
import random


un = FakeData().get_user_name()
names_list = []


class AdminPage:

    def __init__(self, page:Page):
        self.page = page
        self.faker = FakeData()
        # Add data
        self.admin_add_button = self.page.get_by_role('button', name='Add')
        self.admin_user_role = self.page.locator("//label[text()='User Role']/following::div[contains(@class,'oxd-select-wrapper')][1]")
        self.user_role_option = self.page.get_by_role('option', name='Admin')
        self.admin_employee_name = self.page.get_by_placeholder('Type for hints...')
        self.admin_status = self.page.locator("//label[text()='Status']/following::div[contains(@class,'oxd-select-wrapper')]")
        self.status_option = self.page.get_by_role('option', name='Enabled')
        self.user_name = self.page.locator("//label[text()='Username']/following::input[1]")
        self.password_field = self.page.locator("input[type='password']").first
        self.confirm_password_field = self.page.locator("input[type='password']").last
        self.cancel_button = self.page.get_by_role('button', name='Cancel')
        self.save_button = self.page.get_by_role('button', name='Save')

        # Search data in  admin page
        self.admin = self.page.get_by_role('link', name='Admin')
        self.username = self.page.locator("//label[text()='Username']/following::input[1]")
        self.userrole = self.page.locator("//label[text()='User Role']/following::div[contains(@class,'oxd-select-text')][1]")
        self.employeename = self.page.get_by_placeholder('Type for hints...')
        self.status = self.page.locator("//label[text()='Status']/following::div[contains(@class, 'oxd-select-wrapper')]")
        self.search = self.page.get_by_role("button", name='Search')

        #Delete data in admin page
        self.delete_icon = self.page.locator("i.oxd-icon.bi-trash")
        self.yes_delete_button = self.page.get_by_text(" Yes, Delete ")
        self.edit_icon = self.page.locator("i.oxd-icon.bi-pencil-fill")
        self.no_records_found = self.page.locator("span.oxd-text").filter(has_text='No Records Found')

        # error messages 
        self.error_user_role = self.page.locator("//span[text()='Required']").first
        self.error_employee = self.page.locator("//span[text()='Required']").nth(1)
        self.error_status = self.page.locator("//span[text()='Required']").nth(2)
        self.error_username = self.page.locator("//span[text()='Required']").nth(3)
        self.error_password = self.page.locator("//span[text()='Required']").last
        self.error_cnfpassword = self.page.get_by_text("Passwords do not match")
        self.error_password_7_char = self.page.get_by_text("Should have at least 7 characters")
        self.error_password_min_one_number = self.page.get_by_text("Your password must contain minimum 1 number")
        self.error_username_already_exists = self.page.get_by_text("Already exists")

        # data
        self.pw = self.faker.get_password()
        self.name = self.page.locator('p.oxd-userdropdown-name').inner_text()

        #edit 
        self.yes_checkbox = self.page.locator('i.oxd-icon.bi-check.oxd-checkbox-input-icon')

    def admin_page(self):
        self.admin.click()

    def click_add_button(self):
        self.admin_add_button.click()

    def select_userrole_and_status(self, option):
        if option  in ['Admin', 'ESS']:
            self.admin_user_role.click()
            self.page.get_by_role('option', name=option).click()
        elif option in ['Enabled', 'Disabled']:
            self.admin_status.click()
            self.page.get_by_role('option', name=option).click()

    def select_user_role(self):
        self.userrole.click()
        dropdown = self.page.get_by_role('listbox').inner_text().split('\n')
        dropdown.remove('-- Select --')
        op = random.choice(dropdown)
        return op

    def enter_employee_name(self):
        self.admin_employee_name.click()
        self.admin_employee_name.fill(self.name.split()[0])
        self.page.get_by_role('option', name=self.name.split()[0]).first.click(delay=5000)

    def select_status(self):
        self.status.click()
        dropdown = self.page.get_by_role('listbox').inner_text().split('\n')
        dropdown.remove('-- Select --')
        op = random.choice(dropdown)
        return op

    def enter_user_name(self):
        self.username.click()
        self.username.fill(un)
        self.page.wait_for_timeout(2000)

    def enter_password(self, pwd):
        self.password_field.click()
        self.password_field.clear()
        self.password_field.fill(pwd)
        self.page.wait_for_timeout(2000)

    def enter_confirm_password(self, pwd):
        self.confirm_password_field.click()
        self.confirm_password_field.clear()
        self.confirm_password_field.fill(pwd)
        self.page.wait_for_timeout(2000)

    def click_save_button(self):
        self.page.wait_for_timeout(2000)
        self.save_button.click()

    def click_cancel_button(self):
        self.page.wait_for_timeout(2000)
        self.cancel_button.click()

    def click_search(self):
        self.search.click()
        self.page.wait_for_timeout(2000)               

    def delete_item(self):
        self.delete_icon.click()
        self.yes_delete_button.click()

    def edit_user(self,pw):
        self.edit_icon.click()
        self.yes_checkbox.click()
        self.enter_password(pw)
        self.enter_confirm_password(pw)
        self.click_save_button()
        self.page.wait_for_timeout(5000)

    def create_admin_data(self, urole, srole, pwd):
        self.click_add_button()
        self.select_userrole_and_status(urole)
        self.enter_employee_name()
        self.select_userrole_and_status(srole)
        self.enter_user_name()
        self.enter_password(pwd)
        self.enter_confirm_password(pwd)
        self.click_save_button()
        self.page.wait_for_timeout(5000)
    