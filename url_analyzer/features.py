def url_length(url):
    return len(url)

def digit_counts(url):
    digit_count = 0
    for ch in url:
        if ch.isdigit():
            digit_count+=1
    return digit_count

def has_at_sign(url):      # has @ in it?
    return '@' in url

def has_hyphen_sign(url):
    return '-' in url

def has_scheme(url):
    return '://' in url

def has_https(url):
    return url.lower().startswith('https')

def dot_counts(url):
    return url.count('.')

print(url_length("http://a.co"))   
print(digit_counts("abc123")) 
print(url_length("http://abc.com.in"))                        
print(digit_counts("http://paypa1-secure-login.com/verify?id=88213"))  
print(has_at_sign("https://user@free-gift-cards.net/claim"))          
print(has_hyphen_sign("http://a.co"))                   
print(has_scheme("http:what-the-hell456"))              
print(has_https("HTTPS://A.CO"))                        
print(dot_counts("http://192.168.0.1/login.php"))      