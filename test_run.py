# test_run.py

from gps_interface import get_gps_status

# Test Case 1 (exact accident zone)
lat = 17.3456
lon = 78.5523

print("\n=== TEST RUN 1 ===")
status = get_gps_status(lat, lon)
print("OUTPUT:", status)


# Test Case 2 (safe zone)
print("\n=== TEST RUN 2 ===")
status = get_gps_status(17.8000, 78.9000)
print("OUTPUT:", status)