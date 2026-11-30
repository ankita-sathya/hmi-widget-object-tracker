import json

def track_menu_animation(menu_positions: list) -> list:
    """Track smooth animation trajectories for sliding menus."""
    return [menu_positions[i] - menu_positions[i-1] for i in range(1, len(menu_positions))]

def track_gauge_animation(gauge_values: list) -> list:
    """Track smooth animation trajectories for gauges."""
    return [gauge_values[i] - gauge_values[i-1] for i in range(1, len(gauge_values))]

def track_camera_guidelines(camera_positions: list) -> list:
    """Track smooth animation trajectories for camera guidelines."""
    return [camera_positions[i] - camera_positions[i-1] for i in range(1, len(camera_positions))]

def demo() -> dict:
    """Run the object tracker on small built-in realistic sample data."""
    return {
        "menu_animation": track_menu_animation([0, 10, 20, 30]),
        "gauge_animation": track_gauge_animation([0, 10, 20, 30]),
        "camera_guidelines": track_camera_guidelines([0, 10, 20, 30])
    }

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
