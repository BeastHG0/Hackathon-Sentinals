import time
import config


class AlarmManager:
    """
    Tracks overcrowding duration for alarm triggering, and drives periodic
    uploads so the dashboard feels live (updates continuously, not only
    during alerts).
    """

    def __init__(self):
        self.over_start_time = None   # when overcrowding began
        self.alarm_played = False     # avoid repeating alarm every frame
        self.last_upload_time = 0     # last time we uploaded ANY snapshot

    def update(self, head_count):
        now = time.time()
        is_over = head_count > config.MAX_HEADS

        # --- Track how long we've been overcrowded ---
        if is_over:
            if self.over_start_time is None:
                self.over_start_time = now
            elapsed = now - self.over_start_time
        else:
            self.over_start_time = None
            self.alarm_played = False
            elapsed = 0

        # --- Alarm trigger (only once per overcrowding episode) ---
        play_alarm = False
        if is_over and elapsed >= config.ALARM_AFTER and not self.alarm_played:
            play_alarm = True
            self.alarm_played = True

        # --- Upload trigger: always periodic, not just when overcrowded ---
        upload_image = False
        if now - self.last_upload_time >= config.UPLOAD_AFTER:
            upload_image = True
            self.last_upload_time = now

        return play_alarm, upload_image, elapsed