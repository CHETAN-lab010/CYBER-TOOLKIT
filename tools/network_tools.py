
import socket
import urllib.request

def dns_lookup():
    domain = input("Enter domain: ").strip()
    try:
        result = socket.getaddrinfo(domain, None)
        print("\nDNS Results:")
        for item in result:
            print(item[4][0])
    except Exception as error:
        print("DNS Error:", error)

def http_headers():
    url = input("Enter website URL: ").strip()
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    try:
        request = urllib.request.Request(
            url, method="HEAD",
            headers={"User-Agent": "CYBER-TOOLKIT"}
        )
        with urllib.request.urlopen(request, timeout=10) as response:
            print("\nHTTP Status:", response.status)
            for key, value in response.headers.items():
                print(f"{key}: {value}")
    except Exception as error:
        print("HTTP Error:", error)

def local_network_info():
    try:
        hostname = socket.gethostname()
        ip = socket.gethostbyname(hostname)
        print("Hostname:", hostname)
        print("Local IP:", ip)
    except Exception as error:
        print("Network Error:", error)
