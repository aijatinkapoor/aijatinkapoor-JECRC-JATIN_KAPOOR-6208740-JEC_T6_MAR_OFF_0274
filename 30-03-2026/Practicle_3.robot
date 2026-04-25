*** Settings ***
Library  SeleniumLibrary

*** Variables ***
${url}  https://demo.automationtesting.in/Frames.html#Multiple

*** Test Cases ***
Handling Single Frames
    Open Browser  ${url}  chrome
    Maximize Browser Window
    sleep  3s

    Click Element  xpath=//a[@href='#Multiple']

    Select Frame  id=singleframe

    Input Text  xpath=//input[@type='text']  NIk
    Sleep  5s

    Close Browser

Handling Multiple Frames
    Open Browser  ${url}  chrome
    Maximize Browser Window
    sleep  3s

    Click Element  xpath=//a[@href='#Multiple']

    Select Frame  xpath=//iframe[@src='MultipleFrames.html']
    Select Frame  xpath=//iframe[@src='SingleFrame.html']

    Input Text  xpath=//input[@type='text']  NIk
    Sleep  5s

    Close Browser