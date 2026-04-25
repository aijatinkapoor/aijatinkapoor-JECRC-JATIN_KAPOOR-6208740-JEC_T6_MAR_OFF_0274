*** Settings ***
Documentation  handling multiselects
Library  SeleniumLibrary

*** Variables ***
${url}  https://testautomationpractice.blogspot.com/

*** Test Cases ***
handling multiselect
    Open Browser  ${url}  chrome
    Maximize Browser Window
    
    Page Should Contain Element  id=colors
    
    Scroll Element Into View  id=colors
    Sleep  5
    
    ${options}=  Get List Items  id=colors
    Log To Console  ${options}

    Select From List By Index  id=colors  2
    Select From List By Index  id=colors  4

    sleep  3s

    Close Browser