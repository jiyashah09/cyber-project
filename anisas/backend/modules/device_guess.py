"""Rule-based device classification from exposed common services."""


def guess_device(open_ports: list[int]) -> str:
    ports = set(open_ports)
    if 554 in ports:
        return "Camera/IoT Device"
    if 21 in ports:
        return "FTP Server"
    if 22 in ports:
        return "Linux Server"
    if {80, 443} & ports:
        return "Web Server"
    return "Unknown Device"
