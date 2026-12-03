import pytest
from pages.settings_page import SettingsPage


@pytest.mark.mobile
@pytest.mark.smoke
@pytest.mark.regression
def test_settings_search_is_displayed(driver):

    settings_page = SettingsPage(driver)

    settings_page.open_settings()

    assert settings_page.is_search_displayed()
    assert settings_page.get_search_text() == "Search settings"


@pytest.mark.mobile
@pytest.mark.regression
def test_network_and_internet_navigation(driver):

    settings_page = SettingsPage(driver)

    settings_page.open_settings()

    settings_page.open_network_and_internet()

    assert settings_page.is_internet_displayed()