urls = [
    "https://a.co",
    "http://what-the-hell456.com",
    "http://paypa1-secure-login.com/verify?id=88213",
    "https://www.wikipedia.org",
    "https://github.com/pragun-gupta",
    "https://www.python.org/downloads/",
    "http://192.168.0.1/login.php",
    "https://user@free-gift-cards.net/claim",
    "http://amaz0n-support-help.com/signin?session=9f3a7c21",
    "http://www.google.com.account-security-check.info/verify",
]

#with open("url.txt","w") as f:
#    for url in urls:
#        f.write(url+"\n")

L = []
with open("url.txt","r") as f:
    for url in f:
        L.append(url.strip())

print(len(L))

    