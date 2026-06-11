from selenium.webdriver.common.by import By

class TestLocators:
    BASE_URL = "https://stellarburgers.education-services.ru/"
    LOGIN_URL = "https://stellarburgers.education-services.ru/login"
    REGISTER_URL = "https://stellarburgers.education-services.ru/register"
    FORGOT_PASSWORD_URL = "https://stellarburgers.education-services.ru/forgot-password"

    MAIN_LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти в аккаунт']") # Кнопка "Войти в аккаунт" на главной странице
    HEADER_PERSONAL_ACCOUNT_BUTTON = (By.XPATH, ".//a[@href='/account']") # Кнопка "Личный кабинет" в шапке
    HEADER_CONSTRUCTOR_BUTTON = (By.XPATH, ".//p[text()='Конструктор']") # Кнопка "Конструктор" в шапке
    HEADER_LOGO = (By.XPATH, ".//div[@class='AppHeader_header__logo__2D0X2']") # Логотип Stellar Burgers

    TAB_BUNS = (By.XPATH, ".//span[text()='Булки']/parent::div") # Вкладка "Булки"
    TAB_SAUCES = (By.XPATH, ".//span[text()='Соусы']/parent::div") # Вкладка "Соусы"
    TAB_FILLINGS = (By.XPATH, ".//span[text()='Начинки']/parent::div") # Вкладка "Начинки"
    
    ACTIVE_TAB = (By.XPATH, ".//div[contains(@class, 'tab_tab_type_current')]") # Текущий выбранный таб

    REG_NAME_INPUT = (By.XPATH, ".//label[text()='Имя']/following-sibling::input") # Поле ввода Имя для регистрации
    REG_EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following-sibling::input") # Поле ввода Email для регистрации
    REG_PASSWORD_INPUT = (By.XPATH, ".//label[text()='Пароль']/following-sibling::input") # Поле ввода пароля для регистрации
    REG_REGISTER_BUTTON = (By.XPATH, ".//button[text()='Зарегистрироваться']") # Кнопка зарегистрироваться
    REG_PASSWORD_ERROR = (By.XPATH, ".//p[text()='Некорректный пароль']") # Некорректный пароль
    REG_LOGIN_LINK = (By.XPATH, ".//a[@href='/login']") # Ищет тег <a> со ссылкой на логин на странице регистрации

    LOGIN_EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following-sibling::input") # Поле ввода Email для входа
    LOGIN_PASSWORD_INPUT = (By.XPATH, ".//label[text()='Пароль']/following-sibling::input") # Поле ввода пароля для входа
    LOGIN_SUBMIT_BUTTON = (By.XPATH, ".//button[text()='Войти']") # Кнопка "Войти" на форме авторизации

    FORGOT_LOGIN_LINK = (By.XPATH, ".//a[@href='/login']") # Форма восстановления пароля

    PROFILE_EXIT_BUTTON = (By.XPATH, ".//button[text()='Выход']") # Кнопка "Выйти" в личном кабинете
