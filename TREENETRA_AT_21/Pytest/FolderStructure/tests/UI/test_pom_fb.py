import pytest
import os,sys
current_dir = os.path.dirname(os.path.abspath(__file__))
src_path = os.path.join(current_dir, 'POM')
sys.path.append(src_path)
from TREENETRA_AT_21.Pytest.FolderStructure.POM.login import LoginPage


valid_username = '7008379108'
valid_password = 'Agastya@108**'

@pytest.mark.parametrize("username,password,should_succeed",[
    (valid_username, valid_password, True),
    ("Invalid@gmail.com","invalidpassword",False)
])
def test_facebook_login(setup_teardown,username,password,should_succeed):
    login_page = LoginPage(setup_teardown)
    login_page.load()
    login_page.login(username,password)

    current_url = login_page.get_current_url()

    if should_succeed:
        assert "login" not in current_url.lower()
    else:
        assert login_page.is_login_error_displayed()