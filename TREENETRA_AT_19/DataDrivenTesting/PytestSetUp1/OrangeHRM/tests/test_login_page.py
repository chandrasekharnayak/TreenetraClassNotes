import pytest
import json
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'pages')))
from login_page import LoginPage


with open(r"C:\Users\CHANDRASEKHAR\PycharmProjects\TREENETRAYoga\TREENETRACLASSNOTES\TREENETRA_AT_19\DataDrivenTesting\PytestSetUp1\OrangeHRM\data\login_page.json")as f:
    json_data = json.load(f)


@pytest.mark.usefixtures('init_driver')
class TestOrangeHRMLogin:

    @pytest.mark.parametrize("credentials",json_data['valid_credentials'])
    def test_valid_login(self,credentials):
        page = LoginPage(self.driver)
        page.login(credentials['username'],credentials['password'])
        assert "/dashboard" in self.driver.current_url.lower()

    @pytest.mark.negative
    @pytest.mark.parametrize("credentials", json_data["invalid_credentials"])
    def test_invalid_login(self, credentials):
        page = LoginPage(self.driver)
        page.login(credentials["username"], credentials["password"])
        error = page.get_invalid_message()
        assert "Invalid" in error

    @pytest.mark.parametrize("credentials",json_data["field_required"])
    def test_field_required(self,credentials):
        page = LoginPage(self.driver)
        page.login(credentials['username'],credentials['password'])
        required = page.user_field_required()
        assert 'Required' in required



