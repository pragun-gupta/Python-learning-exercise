from urllib.parse import urlparse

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

def digit_ratio(url):
    if len(url) == 0:
        return 0
    num = digit_counts(url)/len(url)
    return round(num,4)

def special_char_count(url):
    a = "?=&%_!$#"
    count=0
    for ch in url:
        if ch in a:
            count+=1
    return count


#print(digit_ratio(""))   
#print(digit_ratio("abc123"))
#print(special_char_count("http://paypa1-secure-login.com/verify?id=88213"))                          

def extract_features(url):
    p = urlparse(url)
    return{
        "url": url,
        "length":url_length(url),
        "digits":digit_counts(url),
        "has_@": has_at_sign(url),
        "has_hyphen": has_hyphen_sign(url),
        "has_://": has_scheme(url),
        "https": has_https(url),
        "dots": dot_counts(url),
        "domain_length": len(p.netloc),
        "path_length": len(p.path),
        "has_query": p.query != "",
        "digit_ratio": digit_ratio(url),
        "special_chars": special_char_count(url),
        }

print(extract_features("http://paypa1-secure-login.com/verify?id=88213")) 
print(extract_features("http://$a.co"))