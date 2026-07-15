import re
text_to_search =""""
[2026-07-16 02:40:11] LOG_LEVEL=ERROR :: User login failed for id=USR_88192 from IP=192.168.1.104. Session duration: 0.00s.
[2026/07/16 02:41:00] LOG_LEVEL=SUCCESS :: User authenticated: id=USR_10321, email=test.user+regex-master@sub.domain.co.uk, ip=10.0.0.55.
[16-07-2026 02:42:15] LOG_LEVEL=WARNING :: Latency spike detected on gateway (350ms). Contact admin@company-name.org or billing@sales.store.net ASAP.
Invalid log entry: missing timestamp here. 
[2026-07-16 03:00:12] LOG_LEVEL=INFO :: Backup completed successfully. Target: /var/log/backup_v2.tar.gz. Total size: 4,120,394 bytes (approx 3.9MB).
[2026-07-16 03:05:59] LOG_LEVEL=CRITICAL :: Database connection dropped! URL: mysql://db_admin:P@$$w0rd123@172.16.254.1:3306/production_db.
[16/Jul/2026:03:10:22 +0000] "GET /api/v1/users/USR_10321/profile HTTP/1.1" 200 4522 "https://referrer.com" "Mozilla/5.0"
[2026-07-16 03:15:00] LOG_LEVEL=DEBUG :: Query trace: SELECT * FROM users WHERE active = 1 AND phone IN ('+1 (555) 019-2834', '022-4918-2231', '+91 98765 43210');

"""
p = re.compile(r'')
matches = p.finditer(text_to_search)
for match in matches:
    print(match)
 