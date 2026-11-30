from src.main import track_menu_animation, track_gauge_animation, track_camera_guidelines, demo

def test_track_menu_animation():
    assert track_menu_animation([0, 10, 20, 30]) == [10, 10, 10]

def test_track_gauge_animation():
    assert track_gauge_animation([0, 10, 20, 30]) == [10, 10, 10]

def test_track_camera_guidelines():
    assert track_camera_guidelines([0, 10, 20, 30]) == [10, 10, 10]

def test_demo():
    result = demo()
    assert result == {
        "camera_guidelines": [10, 10, 10],
        "gauge_animation": [10, 10, 10],
        "menu_animation": [10, 10, 10]
    }
