*** Settings ***
Library  SeleniumLibrary

*** Variables ***
${url}  https://the-internet.herokuapp.com/windows

*** Test Cases ***
Handling Windows
    Open Browser  ${url}  chrome
    Maximize Browser Window
    Sleep  2s

    Click Element  xpath=//a[@href='/windows/new']
    Sleep  2s

    @{windows}  Get Window Handles
    Switch Window  NEW
    Sleep  2s

    Page Should Contain  New Window

    Switch Window  ${windows}[0]

    sleep  2s

    Close Browser

    