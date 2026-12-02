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

print(url_length("http://a.co"))   
print(digit_counts("abc123")) 
print(url_length("http://abc.com.in"))                        
      

def extract_features(url):
    p = urlparse(url)
    return{
        "url": url,
        "domain_length": len(p.netloc),
        "path_length": len(p.path),
        "has_query": p.query != "",
        "length":url_length(url),
        "digits":digit_counts(url),
        "has_@": has_at_sign(url),
        "has_hyphen": has_hyphen_sign(url),
        "has_://": has_scheme(url),
        "https": has_https(url),
        "dots": dot_counts(url)}

print(extract_features("http://paypa1-secure-login.com/verify?id=88213")) 
print(extract_features("http://a.co"))