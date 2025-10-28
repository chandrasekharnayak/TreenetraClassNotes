import pytest
import json
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'pages')))
from login_page import LoginPage


with open(r"C:\Users\CHANDRASEKHAR\PycharmProjects\TREENETRAYoga\TREENETRACLASSNOTES\TREENETRA_AT_19\DataDrivenTesting\PytestSetUp1\OrangeHRM\data\login_page.json")as f:
    json_data = json.load(f)
    print(json_data)
    print(json_data['valid_credentials'][0]['username'])