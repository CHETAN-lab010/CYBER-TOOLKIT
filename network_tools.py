
import socket
import urllib.request
import urllib.error
from urllib.parse import urlparse


def dns_lookup():
    host = input("Enter domain: ").strip()

    try:
        results = socket.getaddrinfo(host, None)
        addresses = sorted(set(item[4][0] for item in results))

        print("\nDNS Results:")
        for ip in addresses:
            print("IP:", ip)

    except socket.gaierror:
        print("DNS lookup failed!")


def http_headers():
    url = input("Enter website URL: ").strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    try:
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            print("Invalid URL!")
            return

        request = urllib.request.Request(
            url,
            method="HEAD",
            headers={"User-Agent": "CYBER-TOOLKIT/1.0"}
        )

        with urllib.request.urlopen(request, timeout=10) as response:
            print("\nHTTP Status:", response.status)
            for key, value in response.headers.items():
                print(key + ":", value)

    except Exception as error:
        print("Request failed:", error)


def local_network_info():
    print("\nDevice:", socket.gethostname())

    try:
        addresses = socket.getaddrinfo(
            socket.gethostname(), None
        )

        for item in addresses:
            ip = item[4][0]
            if ":" not in ip and not ip.startswith("127."):
                print("Local IP:", ip)

    except socket.gaierror:
        print("Network information unavailable.")
