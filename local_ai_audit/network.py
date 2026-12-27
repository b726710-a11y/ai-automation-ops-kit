import ipaddress

def is_private_bind(host: str) -> bool:
    if host in ('localhost', '127.0.0.1', '::1'):
        return True
    if host in ('0.0.0.0', '::', '*'):
        return False
    try:
        ip = ipaddress.ip_address(host)
        cgnat = ipaddress.ip_network('100.64.0.0/10')
        return ip.is_loopback or ip.is_private or (ip.version == 4 and ip in cgnat)
    except ValueError:
        return False
