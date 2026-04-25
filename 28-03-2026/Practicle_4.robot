*** Settings ***
Library  SeleniumLibrary

*** Variables ***
${url}  https://in.bookmyshow.com/explore/home/jaipur

*** Test Cases ***
Screenshots
    Set Screenshot Directory  ${CURDIR}/../Screenshots

    Open Browser  ${url}  chrome
    Maximize Browser Window
    Sleep  2s

    Capture Page Screenshot  fullpage.png

    Capture Element Screenshot  xpath=//img[@alt="Dhurandhar The Revenge"]  dhurandar.png
    sleep  2s

    Close Browser
