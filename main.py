import socket
import subprocess

# ===== SETTINGS =====

SIMPLE_MODE = True
# True  -> szybkie sprawdzanie DNS
# False -> dokładne sprawdzanie WHOIS

INPUT_FILE = "domains.txt"

FREE_FILE = "free.txt"
TAKEN_FILE = "taken.txt"


# ===== DNS CHECK =====

def dns_check(domain):
    try:
        socket.gethostbyname(domain)
        return True
    except socket.gaierror:
        return False


# ===== WHOIS CHECK =====

def whois_check(domain):
    try:
        result = subprocess.run(
            ["whois", domain],
            capture_output=True,
            text=True,
            timeout=10
        )

        output = result.stdout.lower()

        keywords_free = [
            "no match",
            "not found",
            "no entries found",
            "status: free",
            "domain not found"
        ]

        for word in keywords_free:
            if word in output:
                return False

        return True

    except Exception:
        return True


# ===== MAIN =====

with open(INPUT_FILE) as f:
    domains = [line.strip() for line in f if line.strip()]


free_domains = []
taken_domains = []


mode_name = "DNS" if SIMPLE_MODE else "WHOIS"
print("Mode:", mode_name)
print()


for domain in domains:

    print("Checking:", domain)

    if SIMPLE_MODE:
        taken = dns_check(domain)
    else:
        taken = whois_check(domain)

    if taken:
        taken_domains.append(domain)
    else:
        free_domains.append(domain)


print("\n=== FREE DOMAINS ===")
for d in free_domains:
    print(d)

print("\n=== TAKEN DOMAINS ===")
for d in taken_domains:
    print(d)


with open(FREE_FILE, "w") as f:
    for d in free_domains:
        f.write(d + "\n")

with open(TAKEN_FILE, "w") as f:
    for d in taken_domains:
        f.write(d + "\n")


print("\nSaved:")
print(FREE_FILE)
print(TAKEN_FILE)