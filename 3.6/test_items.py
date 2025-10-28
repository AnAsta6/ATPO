def test_add_to_cart_button(browser):
    # Открываем страницу товара
    browser.get("http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/")
    
    # Ищем кнопку добавления в корзину
    add_to_cart_button = browser.find_elements_by_css_selector("button.btn-add-to-basket")
    
    # Проверяем, что кнопка есть на странице
    assert len(add_to_cart_button) > 0, "Add to cart button not found"
