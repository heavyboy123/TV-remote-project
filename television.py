"""
The class supports the following functionality:
- Power on / off toggle
- Channel up / down with wrap-around limits
- Volume up / down with boundary limits
- Mute / unmute behavior that remembers previous volume

"""

class Television:
    """
    A class that represents a basic Television with limited channels and volume.
    """

    # Class constants
    MIN_VOLUME: int = 0
    MAX_VOLUME: int = 2
    MIN_CHANNEL: int = 0
    MAX_CHANNEL: int = 3

    def __init__(self) -> None:
        """
        Create a new Television object.

        Default attributes:
        - Power: Off
        - Muted: False
        - Channel: MIN_CHANNEL
        - Volume: MIN_VOLUME
        """
        self.__status: bool = False
        self.__muted: bool = False
        self.__volume: int = Television.MIN_VOLUME
        self.__channel: int = Television.MIN_CHANNEL
        self.__prev_volume: int = Television.MIN_VOLUME

    def power(self) -> None:
        """Toggle the power state of the Television."""
        self.__status = not self.__status

    def mute(self) -> None:
        """
        Toggle the mute state if the Television is powered on.

        When muting, the current volume is stored and set to zero.
        When unmuting, the previous volume is restored.
        """
        if self.__status:
            if not self.__muted:
                self.__muted = True
                self.__prev_volume = self.__volume
                self.__volume = Television.MIN_VOLUME
            else:
                self.__muted = False
                self.__volume = self.__prev_volume

    def channel_up(self) -> None:
        """
        Increase the channel number by one, wrapping to MIN_CHANNEL
        if the limit has been reached. Only works when powered on.
        """
        if self.__status:
            if self.__channel >= Television.MAX_CHANNEL:
                self.__channel = Television.MIN_CHANNEL
            else:
                self.__channel += 1

    def channel_down(self) -> None:
        """
        Decrease the channel number by one, wrapping to MAX_CHANNEL
        if at MIN_CHANNEL. Only works when powered on.
        """
        if self.__status:
            if self.__channel <= Television.MIN_CHANNEL:
                self.__channel = Television.MAX_CHANNEL
            else:
                self.__channel -= 1

    def volume_up(self) -> None:
        """
        Increase volume by one step when powered on.

        If muted, unmute first and restore previous volume before raising.
        Volume is limited to MAX_VOLUME.
        """
        if self.__status:
            if self.__muted:
                self.__muted = False
                self.__volume = self.__prev_volume

            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

            self.__prev_volume = self.__volume

    def volume_down(self) -> None:
        """
        Decrease volume by one step when powered on.

        If muted, unmute first and restore previous volume before lowering.
        Volume is limited to MIN_VOLUME.
        """
        if self.__status:
            if self.__muted:
                self.__muted = False
                self.__volume = self.__prev_volume

            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

            self.__prev_volume = self.__volume

    def __str__(self) -> str:
        """
        Return a formatted string representing the TV state.
        """
        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}"
