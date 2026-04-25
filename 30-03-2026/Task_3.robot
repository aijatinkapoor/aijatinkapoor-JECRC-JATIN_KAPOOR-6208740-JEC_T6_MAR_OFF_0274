#Task 3
#
#Navigate to amazon
#Click on electronic in tab
#Check on 'boat' checkbox
#click on any product before clicking store the name of product
#switch to new window
#assert the product name is present in the new window
#print the actual price, discounted price and the percentage
#scroll to add to cart and click on the button
#click on cart icon on top right corner
#check if same product has been added

*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${url}  https://www.amazon.in/

*** Test Cases ***
Amazon
    Open Browser    ${url}  chrome
    Maximize Browser Window
    Sleep    1s

    Click Element    xpath=//a[@href="/electronics/b/?ie=UTF8&node=976419031&ref_=nav_cs_electronics"]
    Sleep    2s

    Click Element    xpath=//input[@id="apb-browse-refinements-checkbox_6"]/parent::label/parent::div
    Sleep    3s
    
    ${prod_name}=  Get Text    //div[@data-component-id="24"]//h2/span
    Click Element    xpath=//div[@data-component-id="24"]//img
    Sleep    2s

    Switch Window    NEW
    
    Page Should Contain    ${prod_name}
    
    
    ${actual_price}=  Get Text    xpath=(//div[@id="corePriceDisplay_desktop_feature_div"]//span[@aria-hidden="true"])[4]
    ${discounted_price}=  Get Text   xpath=(//div[@id="corePriceDisplay_desktop_feature_div"]//span[@aria-hidden="true"])[2]
    ${percent}=  Get Text    xpath=(//div[@id="corePriceDisplay_desktop_feature_div"]//span[@aria-hidden="true"])[1]

    Log To Console    Actual Price:${actual_price}
    Log To Console    Discounted Price:${discounted_price}
    Log To Console    Percentage:${percent}

    Scroll Element Into View    id=add-to-cart-button
    Sleep    1s
    Click Element    id=add-to-cart-button
    Sleep    1s
    Click Element    id=nav-cart
    Sleep    1s
    
    Page Should Contain    ${prod_name}
    
    Close Browser