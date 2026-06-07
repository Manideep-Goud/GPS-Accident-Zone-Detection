# gps_interface.py

from zone_detector import detect_zone


def get_gps_status(lat, lon):
    """
    Returns:
        1 → Danger zone
        0 → Safe zone
    """
    return detect_zone(lat, lon)


if __name__ == "__main__":

    status = get_gps_status(17.3456, 78.5523)
    print("\nFINAL GPS STATUS:", status)