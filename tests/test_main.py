from src.main import find_broken_selectors, repair_selectors, update_widget_tree, demo

def test_find_broken_selectors():
    ui_layout = {
        "button1": {"selector": {"id": "btn1"}, "text": "Submit"},
        "button2": {"selector": {}, "text": "Cancel"}
    }
    broken = find_broken_selectors(ui_layout)
    assert broken == ["button2"]

def test_repair_selectors():
    ui_layout = {
        "button1": {"selector": {"id": "btn1"}, "text": "Submit"},
        "button2": {"selector": {}, "text": "Cancel"}
    }
    broken = ["button2"]
    repaired = repair_selectors(ui_layout, broken)
    assert repaired == {
        "button1": {"selector": {"id": "btn1"}, "text": "Submit"},
        "button2": {"selector": {"id": "auto_button2"}, "text": "Cancel"}
    }

def test_update_widget_tree():
    ui_layout = {
        "button1": {"selector": {"id": "btn1"}, "text": "Submit"},
        "button2": {"selector": {"id": "auto_button2"}, "text": "Cancel"}
    }
    updates = {"button1": {"text": "Submit Form"}}
    updated = update_widget_tree(ui_layout, updates)
    assert updated == {
        "button1": {"selector": {"id": "btn1"}, "text": "Submit Form"},
        "button2": {"selector": {"id": "auto_button2"}, "text": "Cancel"}
    }

def test_demo():
    result = demo()
    assert result == {
        "button1": {"selector": {"id": "btn1"}, "text": "Submit Form"},
        "button2": {"selector": {"id": "auto_button2"}, "text": "Cancel"}
    }
