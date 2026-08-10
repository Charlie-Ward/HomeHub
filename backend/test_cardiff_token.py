import re
import requests


BASE_URL = (
    "https://app-cprd-webformsproxy-prd.azurewebsites.net/"
)


session = requests.Session()

response = session.get(
    BASE_URL,
    timeout=15,
)


print("Status:", response.status_code)

print()
print("Cookies:")
print(session.cookies.get_dict())

print()
print("Content length:")
print(len(response.text))


patterns = [
    r'name="__RequestVerificationToken"[^>]*value="([^"]+)"',
    r'name="VerificationToken"[^>]*value="([^"]+)"',
    r'"VerificationToken"\s*:\s*"([^"]+)"',
]


for pattern in patterns:

    match = re.search(
        pattern,
        response.text,
        re.IGNORECASE,
    )

    if match:

        token = match.group(1)

        print()
        print("FOUND TOKEN")
        print("Length:", len(token))
        print("Starts with:", token[:10])

        break

else:

    print()
    print("No token found in HTML")