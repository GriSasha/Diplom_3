from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def open_page(self, url):
        self.driver.get(url)

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def click_to_element(self, locator):
        self.find_element(locator).click()

    def add_text_to_element(self, locator, text):
        self.find_element(locator).send_keys(text)

    def get_text_from_element(self, locator):
        return self.find_element(locator).text
    
    def wait_visibility_of_element(self, locator, time=20):
        return WebDriverWait(self.driver, time).until(EC.visibility_of_element_located(locator))

    def wait_element_to_be_clickable(self, locator, time=20):
        return WebDriverWait(self.driver, time).until(EC.element_to_be_clickable(locator))
    
    def wait_for_text_in_element(self, locator, text, time=20):
        return WebDriverWait(self.driver, time).until(EC.text_to_be_present_in_element(locator, text))

    def wait_number_in_element_to_be_greater_than(self, locator, value, time=20):
        return WebDriverWait(self.driver, time).until(
            lambda d: int(d.find_element(*locator).text) > value)

    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def click_with_js(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)
    
    def drag_and_drop(self, locator_from, locator_to):
        source = self.find_element(locator_from)
        target = self.find_element(locator_to)

        script = """
    const source = arguments[0];
    const target = arguments[1];
    const dataTransfer = new DataTransfer();

    source.dispatchEvent(new DragEvent('dragstart', {
        dataTransfer: dataTransfer,
        bubbles: true
    }));

    target.dispatchEvent(new DragEvent('dragenter', {
        dataTransfer: dataTransfer,
        bubbles: true
    }));

    target.dispatchEvent(new DragEvent('dragover', {
        dataTransfer: dataTransfer,
        bubbles: true
    }));

    target.dispatchEvent(new DragEvent('drop', {
        dataTransfer: dataTransfer,
        bubbles: true
    }));

    source.dispatchEvent(new DragEvent('dragend', {
        dataTransfer: dataTransfer,
        bubbles: true
    }));
    """

        self.driver.execute_script(script, source, target)


    
    def wait_overlay_disappears(self, locator, time=20):
        return WebDriverWait(self.driver, time).until(EC.invisibility_of_element_located(locator))
    
    def click_element_if_blocker(self, block_locator, element_locator):
        self.wait_overlay_disappears(block_locator)
        self.wait_element_to_be_clickable(element_locator)
        self.click_with_js(element_locator)

    def wait_for_valid_text_in_element(self, locator, invalid_text, time=20):
        return WebDriverWait(self.driver, time).until(lambda d: (
            (text := d.find_element(*locator).text).strip() != ''
            and text != invalid_text))


