import json

def find_broken_selectors(ui_layout: dict) -> list:
    """Identify selectors with missing or incorrect attributes."""
    broken = []
    for widget, props in ui_layout.items():
        if 'selector' in props and not props['selector'].get('id'):
            broken.append(widget)
    return broken

def repair_selectors(ui_layout: dict, broken: list) -> dict:
    """Repair broken selectors by generating new IDs."""
    for widget in broken:
        ui_layout[widget]['selector']['id'] = f"auto_{widget}"
    return ui_layout

def update_widget_tree(ui_layout: dict, updates: dict) -> dict:
    """Update the widget tree with new properties."""
    for widget, props in updates.items():
        ui_layout[widget].update(props)
    return ui_layout

def demo() -> dict:
    """Run the agent on sample data."""
    ui_layout = {
        "button1": {"selector": {"id": "btn1"}, "text": "Submit"},
        "button2": {"selector": {}, "text": "Cancel"}
    }
    broken = find_broken_selectors(ui_layout)
    repaired = repair_selectors(ui_layout, broken)
    updated = update_widget_tree(repaired, {"button1": {"text": "Submit Form"}})
    return updated

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
