import pytest
from string_utils import StringUtils

@pytest.fixture
def utils():
    return StringUtils()

# --- capitalize ---

def test_capitalize_positive(utils):
    assert utils.capitalize("skypro") == "Skypro"
    assert utils.capitalize("TEST") == "Test"
    assert utils.capitalize("123abc") == "123abc"
    assert utils.capitalize("04 апреля 2023") == "04 апреля 2023"

def test_capitalize_empty_string(utils):
    assert utils.capitalize("") == ""

def test_capitalize_space_string(utils):
    assert utils.capitalize("   ") == "   "

# --- trim ---

def test_trim_positive(utils):
    assert utils.trim("   skypro") == "skypro"
    assert utils.trim("no_spaces") == "no_spaces"
    assert utils.trim("  multiple   spaces") == "multiple   spaces"

def test_trim_empty_string(utils):
    assert utils.trim("") == ""

def test_trim_only_spaces(utils):
    assert utils.trim("   ") == ""

# --- contains ---

def test_contains_positive(utils):
    assert utils.contains("SkyPro", "S") is True
    assert utils.contains("SkyPro", "y") is True
    assert utils.contains("123", "2") is True

def test_contains_negative(utils):
    assert utils.contains("SkyPro", "U") is False
    assert utils.contains("SkyPro", "z") is False

def test_contains_empty_string(utils):
    assert utils.contains("", "a") is False

def test_contains_symbol_empty(utils):
    # Поведение зависит от реализации: index("") выбросит ValueError,
    # но в текущей реализации это обрабатывается и вернёт False.
    assert utils.contains("SkyPro", "") is False

# --- delete_symbol ---

def test_delete_symbol_positive(utils):
    assert utils.delete_symbol("SkyPro", "k") == "SyPro"
    assert utils.delete_symbol("SkyPro", "Pro") == "Sky"
    assert utils.delete_symbol("aaaa", "a") == ""
    assert utils.delete_symbol("123123", "2") == "1313"

def test_delete_symbol_not_found(utils):
    assert utils.delete_symbol("SkyPro", "z") == "SkyPro"
    assert utils.delete_symbol("123", "9") == "123"

def test_delete_symbol_empty_string(utils):
    assert utils.delete_symbol("", "a") == ""

def test_delete_symbol_delete_all(utils):
    assert utils.delete_symbol("aaaa", "a") == ""
    def test_capitalize_none_raises(utils):
     with pytest.raises(AttributeError):
        utils.capitalize(None)

def test_trim_none_raises(utils):
    with pytest.raises(AttributeError):
        utils.trim(None)

def test_contains_none_raises(utils):
    with pytest.raises(AttributeError):
        utils.contains(None, "a")
    with pytest.raises(AttributeError):
        utils.contains("abc", None)

def test_delete_symbol_none_raises(utils):
    with pytest.raises(AttributeError):
        utils.delete_symbol(None, "a")
    with pytest.raises(AttributeError):
        utils.delete_symbol("abc", None)







        #коммит для Pull Reguest