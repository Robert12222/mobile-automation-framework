
import pytest
from pages.settings_page import SettingsPage
from utils.data_loader import load_test_data


# Load external test data
TEST_DATA = load_test_data("settings_data.json")

VALID_SEARCHES = TEST_DATA["valid_searches"]
INVALID_SEARCHES = TEST_DATA["invalid_searches"]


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


@pytest.mark.mobile
@pytest.mark.regression
def test_connected_devices_navigation(driver):

    settings_page = SettingsPage(driver)

    settings_page.open_settings()
    settings_page.open_connected_devices()

    assert settings_page.is_pair_new_device_displayed()


@pytest.mark.mobile
@pytest.mark.regression
def test_apps_navigation(driver):

    settings_page = SettingsPage(driver)

    settings_page.open_settings()
    settings_page.open_apps()

    assert settings_page.is_default_apps_displayed()


@pytest.mark.mobile
@pytest.mark.regression
def test_display_navigation(driver):

    settings_page = SettingsPage(driver)

    settings_page.open_settings()
    settings_page.open_display()

    assert settings_page.is_brightness_level_displayed()


@pytest.mark.mobile
@pytest.mark.regression
def test_back_navigation(driver):

    settings_page = SettingsPage(driver)

    settings_page.open_settings()
    settings_page.open_network_and_internet()
    settings_page.navigate_back()

    assert settings_page.is_search_displayed()


# Positive data-driven search tests
@pytest.mark.mobile
@pytest.mark.regression
@pytest.mark.parametrize(
    "query, expected_result",
    [
        pytest.param(
            data["query"],
            data["expected_result"],
            id=data["id"]
        )
        for data in VALID_SEARCHES
    ]
)
def test_valid_settings_search(driver, query, expected_result):

    settings_page = SettingsPage(driver)

    settings_page.open_settings()
    settings_page.open_search()
    settings_page.search_for(query)

    assert settings_page.is_search_result_displayed(
        expected_result
    ), f"Expected search result '{expected_result}' was not displayed"


# Negative data-driven search tests
@pytest.mark.mobile
@pytest.mark.regression
@pytest.mark.parametrize(
    "query",
    [
        pytest.param(
            data["query"],
            id=data["id"]
        )
        for data in INVALID_SEARCHES
    ]
)
def test_invalid_settings_search(driver, query):

    settings_page = SettingsPage(driver)

    settings_page.open_settings()
    settings_page.open_search()
    settings_page.search_for(query)

    assert settings_page.is_no_results_displayed(), (
        f"No results message was not displayed for '{query}'"
    )

    actual_text = settings_page.get_no_results_text().strip()

    # Support local and GitHub Actions Android emulators
    expected_messages = [
        "No results",
        f"No results for {query}"
    ]

    assert actual_text in expected_messages, (
        f"Unexpected no results message: '{actual_text}'. "
        f"Expected one of: {expected_messages}"
    )


# Search input test
@pytest.mark.mobile
@pytest.mark.regression
def test_search_input(driver):

    settings_page = SettingsPage(driver)

    settings_page.open_settings()
    settings_page.open_search()

    assert settings_page.is_search_input_displayed()

    settings_page.search_for("Wi-Fi")

    assert settings_page.get_search_input_text() == "Wi-Fi"


# Scroll down test
@pytest.mark.mobile
@pytest.mark.regression
def test_scroll_down(driver):

    settings_page = SettingsPage(driver)

    settings_page.open_settings()

    assert settings_page.scroll_to_top(), (
        "Could not reach the top of Settings"
    )

    assert settings_page.is_network_and_internet_visible(), (
        "Network & internet was not visible before scrolling"
    )

    for _ in range(5):

        settings_page.scroll_down()

        if not settings_page.is_network_and_internet_visible():
            break

    assert not settings_page.is_network_and_internet_visible(), (
        "Network & internet remained visible after scrolling down"
    )


# Scroll up test
@pytest.mark.mobile
@pytest.mark.regression
def test_scroll_up(driver):

    settings_page = SettingsPage(driver)

    settings_page.open_settings()

    assert settings_page.scroll_to_bottom(), (
        "Could not reach the bottom of Settings"
    )

    assert not settings_page.is_network_and_internet_visible(), (
        "Network & internet should not be visible at the bottom"
    )

    for _ in range(15):

        settings_page.scroll_up()

        if settings_page.is_network_and_internet_visible():
            break

    assert settings_page.is_network_and_internet_visible(), (
        "Network & internet was not visible after scrolling up"
    )


# Scroll to a specific element
@pytest.mark.mobile
@pytest.mark.regression
def test_scroll_to_specific_element(driver):

    settings_page = SettingsPage(driver)

    settings_page.open_settings()

    assert settings_page.scroll_to_top(), (
        "Could not reach the top of Settings"
    )

    assert not settings_page.is_about_phone_visible(), (
        "Device information should initially be off-screen"
    )

    element = settings_page.scroll_to_about_phone()

    assert element.is_displayed(), (
        "Device information was not displayed after scrolling"
    )

    # Support physical devices and Android emulators
    expected_labels = [
        "About phone",
        "About emulated device"
    ]

    actual_text = element.text.strip()

    assert actual_text in expected_labels, (
        f"Unexpected element located: '{actual_text}'. "
        f"Expected one of: {expected_labels}"
    )


# Scroll to the bottom of Settings
@pytest.mark.mobile
@pytest.mark.regression
def test_scroll_to_bottom(driver):

    settings_page = SettingsPage(driver)

    settings_page.open_settings()

    assert settings_page.scroll_to_top(), (
        "Could not reach the top of Settings"
    )

    assert settings_page.scroll_to_bottom(), (
        "The bottom of Settings was not reached"
    )

    assert settings_page.is_about_phone_visible(), (
        "Device information was not visible at the bottom"
    )

    can_scroll_more = settings_page.scroll_down()

    assert can_scroll_more is False, (
        "Settings could still scroll down after reaching the bottom"
    )
