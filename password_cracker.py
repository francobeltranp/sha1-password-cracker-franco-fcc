import hashlib

def crack_sha1_hash(hash, use_salts = False):
    with open('top-10000-passwords.txt', 'r') as f:
        passwords = [line.strip() for line in f]
    
    if not use_salts:
        for password in passwords:
            hashed = hashlib.sha1(password.encode()).hexdigest()
            if hashed == hash:
                return password
    else:
        with open('known-salts.txt', 'r') as f:
            salts = [line.strip() for line in f]
        
        for password in passwords:
            for salt in salts:
                hashed_prepend = hashlib.sha1((salt + password).encode()).hexdigest()
                if hashed_prepend == hash:
                    return password
                
                hashed_append = hashlib.sha1((password + salt).encode()).hexdigest()
                if hashed_append == hash:
                    return password
    
    return "PASSWORD NOT IN DATABASE"