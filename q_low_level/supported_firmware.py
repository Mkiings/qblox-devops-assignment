"""Firmware compatibility check in q_low_level (illustrative).

pip cannot resolve firmware versions, so q_low_level keeps the list of
firmware MAJOR versions it supports and checks the device on connect.
"""

SUPPORTED_FIRMWARE_MAJORS = {2, 3}  # update in an MR when a new firmware MAJOR passes HIL


class UnsupportedFirmwareError(RuntimeError):
    pass


def check_firmware(device_version: str, package_version: str) -> None:
    major = int(device_version.lstrip("v").split(".")[0])
    if major not in SUPPORTED_FIRMWARE_MAJORS:
        raise UnsupportedFirmwareError(
            f"Firmware {device_version} is not supported by q_low_level {package_version}. "
            f"Supported firmware major versions: {sorted(SUPPORTED_FIRMWARE_MAJORS)}. "
            "Upgrade q_low_level or the firmware."
        )
