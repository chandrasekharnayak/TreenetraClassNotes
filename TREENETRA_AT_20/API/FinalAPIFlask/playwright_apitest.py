from playwright.sync_api import sync_playwright

BASE_URL = 'http://127.0.0.1:5000'

LOGIN_DATA = {
    'username':'k.csnayak108@gmail.com',
    'password':'Password@123'
}


def run(playwright):

    request_context  = playwright.request.new_context()

    #1. Login to get jwt token

    login_response = request_context.post(f"{BASE_URL}/login",data= LOGIN_DATA)
    print(login_response.status)
    assert login_response.status == 302, "Login failed"

    redirect_url = login_response.headers.get("Location","")
    token = redirect_url.split("token=")[1] if "token=" in redirect_url else None
    assert token, "Token not found"
    print("JWT token obtained.", token)

    headers = {
        "Authorization":f"Bearer {token}"
    }



with sync_playwright() as playwright:
    run(playwright)