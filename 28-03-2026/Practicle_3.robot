*** Settings ***
Library  SeleniumLibrary

*** Variables ***
${url}  https://inc.in/
${ele}  (//div[@class='section_2_home_box_img img'])[7]

*** Test Cases ***
Javascript Executor
    Open Browser  ${url}  chrome
    Maximize Browser Window
    sleep  2s

    Execute Javascript  window.scrollTo(0, document.body.scrollHeight)
    Sleep  3s

    Execute Javascript  window.scrollBy(0,0)
    sleep  3s

    Execute Javascript  window.scrollBy(0, 500)
    sleep  3s
    
    Execute Javascript  window.scrollBy(0, -200)
    sleep  3s

    ${element}=  Get WebElement  ${ele}

    Execute Javascript  arguments[0].click();  ARGUMENTS  ${element}
    Sleep  3s

    Close Browser
