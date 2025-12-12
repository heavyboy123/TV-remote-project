"""
Unit tests for the Television class.
"""

from television import Television


def test_power():
    tv = Television()
    tv.power()
    assert "Power = True" in str(tv)
    tv.power()
    assert "Power = False" in str(tv)


def test_channel_wrap():
    tv = Television()
    tv.power()
    for _ in range(5):
        tv.channel_up()
    assert "Channel = 1" in str(tv)


def test_volume_limits():
    tv = Television()
    tv.power()
    for _ in range(10):
        tv.volume_up()
    assert "Volume = 2" in str(tv)
    for _ in range(10):
        tv.volume_down()
    assert "Volume = 0" in str(tv)
