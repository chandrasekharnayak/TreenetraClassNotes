*** Settings ***
Library     SeleniumLibrary
Variables   locators_flipkart.robot
Suite Setup     Open The Browsers
Suite Teardown  Close Browser


*** Variables ***

${URL}      vbdklcbkec
${BROWSER}      Chrome
${id}       8895139108
${OTP}      123456
${WAIT}     10s



*** Test Cases ***
Open the Flip Kart Page
    [documentatation]   verify the login functionality of the Fliokart
    Wait Until Page Contains Element   ${Login}     ${wait}
    Click element   ${Login}
    Input Text      ${Email}    88951398108
    Click Buuton    {Request}






*** Keywords ****
Open The Browsers
    Open Browser    ${URL}      ${BROWSER}
    Maximize Browser Window