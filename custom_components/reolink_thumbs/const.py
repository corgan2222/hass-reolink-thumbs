DOMAIN = "reolink_thumbs"

CONF_SNAPSHOT_DIRECTORY = "snapshot_directory"
CONF_SNAPSHOT_PATTERN = "snapshot_pattern"
CONF_SNAPSHOT_TOLERANCE = "snapshot_tolerance"
# Seconds into a recording the thumbnail is taken from. Kept under this key
# since 0.2.8, where it was stored in the entry data instead of the options.
CONF_SCREENSHOT_DELAY = "screenshot_delay_sec"

DEFAULT_SNAPSHOT_PATTERN = "Snapshot_%Y%m%d_%H%M%S*"
DEFAULT_SNAPSHOT_TOLERANCE = 0
