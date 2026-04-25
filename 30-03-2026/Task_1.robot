*** Settings ***
Library  SeleniumLibrary

*** Variables ***
${url}  https://testautomationpractice.blogspot.com/

*** Test Cases ***
Task
    Open Browser  ${url}  chrome
    Maximize Browser Window
    sleep  2s

    Scroll Element Into View  xpath=//button[text()='Popup Windows']
    Sleep  2s

    Click Button  xpath=//button[text()='Popup Windows']
    sleep  2s

    @{windows}  Get Window Handles
    @{titles}  Get Window Titles

    Switch Window  NEW
    Log To Console  ${titles}

    Switch Window  ${windows}[0]

    Page Should Contain Button  //button[text()='Popup Windows']

    Close Browser