from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class ContactPage(BasePage):

    path = "/contact"

    def __init__(self, page: Page):
        super().__init__(page)
        self.contact_nav = page.locator("[data-test=\"nav-contact\"]")
        self.first_name= page.locator("[data-test=\"first-name\"]")
        self.last_name= page.locator("[data-test=\"last-name\"]")
        self.email= page.locator("[data-test=\"email\"]")
        self.subject = page.locator("[data-test=\"subject\"]")
        self.attachment= page.locator("[data-test=\"attachment\"]")
        self.message = page.locator("[data-test=\"message\"]")
        self.submit_button= page.locator("[data-test=\"contact-submit\"]")
        self.success_message = page.get_by_role("alert")
        self.page_load_element = page.locator("xpath=//app-contact//h3[contains(text(),'Contact')]")
        self.error_message =page.locator("xpath=//*[contains(@data-test,'error')]")

    def submit_contact_form(self,fn,ln,email,subject,message):

        self.first_name.fill(fn)
        self.last_name.fill(ln)
        self.email.fill(email)
        if subject is not None:
         self.subject.select_option(subject)
        self.message.fill(message)
        self.attachment.set_input_files("test_data/files/sample.txt")
        self.submit_button.click()

    def get_error_messages(self) -> list[str]:
        expect(self.error_message.first).to_be_visible()
        all_error_messages: list[str] = []  # 1. start with an empty list
        for error in self.error_message.all():  # 2. go through each error element
            all_error_messages.append(error.inner_text().strip())  # 3. add its stripped text
        return all_error_messages

    def go_to_contact(self):

        self.go_to_menu("Contact")
        self.expect_loaded(self.path,self.page_load_element)
        return self


