import requests
import hashlib

def check_password_stolen(password):
    sha1_password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    prefix = sha1_password[:5]
    suffix = sha1_password[5:]
    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        for line in response.text.splitlines():
            hash_suffix, count = line.split(':')
            if hash_suffix == suffix:
                return f"⚠️ Password has been stolen {count} times!"
        return "✅ Password is safe."
    
    except requests.exceptions.RequestException as e:
        return f"❌ Error checking password: {e}"

def main():
    while True:
        password = input("Enter a password to check (or 'quit' to exit): ")
        if password.lower() == 'quit':
            print("Exiting program...")
            break
        result = check_password_stolen(password)
        print(result)
        print("-" * 50)

if __name__ == "__main__":
    print("Password Security Checker - October 17, 2025")
    print("Powered by Have I Been Pwned API")
    print("=" * 50)
    main()