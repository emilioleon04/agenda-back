import pytest
from app.validation import validators

def test_validate_name():
    assert validators.validate_name("Juan Perez") == "Juan Perez"
    assert validators.validate_name("José María") == "José María"
    
    with pytest.raises(ValueError):
        validators.validate_name("") # Too short
    with pytest.raises(ValueError):
        validators.validate_name("a" * 81) # Too long
    with pytest.raises(ValueError):
        validators.validate_name("Juan123") # Numbers not allowed

def test_validate_phone():
    assert validators.validate_phone("1234567") == "1234567"
    assert validators.validate_phone("+1234567890") == "+1234567890"
    assert validators.validate_phone(" 123-456-7890 ") == "1234567890" # Should clean
    
    with pytest.raises(ValueError):
        validators.validate_phone("123") # Too short
    with pytest.raises(ValueError):
        validators.validate_phone("1234567890123456") # Too long
    with pytest.raises(ValueError):
        validators.validate_phone("abc") # Not digits

def test_validate_label():
    assert validators.validate_label("familia") == "familia"
    assert validators.validate_label("") == ""
    assert validators.validate_label(None) == ""
    
    with pytest.raises(ValueError):
        validators.validate_label("invalid")

def test_validate_notes():
    assert validators.validate_notes("Some notes") == "Some notes"
    assert validators.validate_notes(None) == ""
    
    with pytest.raises(ValueError):
        validators.validate_notes("a" * 501) # Too long
    with pytest.raises(ValueError):
        validators.validate_notes("<b>HTML</b>") # HTML not allowed
