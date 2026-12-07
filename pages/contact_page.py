from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class ContactPage(BasePage):

    path = "contact"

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
        self.page_load_element = page.locator("xpath=//app-contact//h3[contains(text(),'Contact')]")

    def submit_contact_form(self,fn,ln,email,subject,message):

        self.go_to_menu("Contact")
        self.expect_loaded(self.path,self.page_load_element)
        self.subject.select_option(subject)
        self.message.fill(message)
        self.attachment.set_input_files("test_data/files/sample.txt")
        self.submit_button.click()


