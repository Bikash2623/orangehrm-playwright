class EmployeePage:

    def __init__(self, page):
        self.page = page

        # Employee form fields
        self.first_name = page.locator("input[name='firstName']")
        self.middle_name = page.locator("input[name='middleName']")
        self.last_name = page.locator("input[name='lastName']")

        self.employee_id = page.locator(
            "div.oxd-input-group"
        ).filter(has_text="Employee Id").locator("input")

        # Buttons
        self.save_button = page.get_by_role("button", name="Save")
        self.search_button = page.get_by_role("button", name="Search")

        # Employee List
        self.employee_list = page.get_by_role(
            "link",
            name="Employee List"
        )

        # Employee search field
        self.employee_name = page.locator(
            "input[placeholder='Type for hints...']"
        ).first

        # Search result
        self.employee_result = page.locator(
            ".oxd-table-card"
        ).first

        self.employee_name_link = self.page.get_by_text(
         "ayushedit",
             exact=True
    )
        # Edit button
        self.edit_button = page.get_by_role(
            "button",
            name="Edit"
        )

    # -------------------------
    # Employee Form
    # -------------------------

    def enter_first_name(self, first_name):
        self.first_name.fill(first_name)

    def enter_middle_name(self, middle_name):
        self.middle_name.fill(middle_name)

    def enter_last_name(self, last_name):
        self.last_name.fill(last_name)

    def enter_employee_id(self, employee_id):
        self.employee_id.fill(employee_id)

    def click_save(self):
        self.save_button.click()

    # -------------------------
    # Employee List
    # -------------------------

    def click_employee_list(self):
        self.employee_list.click()

    def search_employee(self, employee_name):
        self.employee_name.fill(employee_name)

    def click_search(self):
        self.search_button.click()

    # -------------------------
    # Edit Employee
    # -------------------------

    def click_employee_result(self):
        self.employee_name_link.click()

    def click_edit(self):
        self.edit_button.click()