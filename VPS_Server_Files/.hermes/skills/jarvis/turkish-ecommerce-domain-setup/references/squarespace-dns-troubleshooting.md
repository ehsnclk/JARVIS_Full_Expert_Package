# Squarespace DNS Troubleshooting Reference

## Real Case: aneve.studio Domain Issues

### Symptoms
- User reports "page not found" in Safari
- Domain purchased through Squarespace
- Shows as "Active" in domain panel
- DNS appears to resolve correctly

### Investigation Results (May 2026)
```bash
# DNS Resolution - WORKING
dig aneve.studio A
# Returns: 198.49.23.144, 198.49.23.145, 198.185.159.144, 198.185.159.145

# HTTP Response - WORKING  
curl -I https://aneve.studio
# Returns: HTTP/2 200 OK, valid SSL

# Content Analysis - ISSUE FOUND
curl https://aneve.studio
# Returns: Squarespace "Coming Soon" parking page
```

### Root Cause
Domain purchased and DNS configured, but **no website created yet**. Squarespace shows parking page until site is published.

### Resolution Steps
1. **Verify technical status** (DNS, SSL, connectivity) ✅
2. **Identify actual issue** (no site content, not DNS)
3. **Guide user to site creation** via "BİR WEB SİTESİ OLUŞTURUN" button
4. **Browser cache clear** as secondary measure

### Key Lessons
- "Page not found" doesn't always mean DNS failure
- Check parking pages vs. actual 404s
- Squarespace requires explicit site creation after domain purchase
- Technical verification prevents wild goose chases

## DNS Verification Commands

### Quick Health Check
```bash
# A Record resolution
dig +short A domain.com

# CNAME check for www
dig +short CNAME www.domain.com  

# Nameserver verification
dig +short NS domain.com

# Response time test
curl -w "@curl-format.txt" -o /dev/null -s https://domain.com
```

### Curl Format Template (`curl-format.txt`)
```
     time_namelookup:  %{time_namelookup}\n
        time_connect:  %{time_connect}\n
     time_appconnect:  %{time_appconnect}\n
    time_pretransfer:  %{time_pretransfer}\n
       time_redirect:  %{time_redirect}\n
  time_starttransfer:  %{time_starttransfer}\n
                     ----------\n
          time_total:  %{time_total}\n
            http_code:  %{http_code}\n
```

## Common Squarespace DNS Patterns

### Healthy Configuration
- **A Records**: 4 Squarespace IPs (198.x.x.x range)
- **CNAME**: www → ext-sq.squarespace.com  
- **Nameservers**: Google Domains DNS (ns-cloud-*.googledomains.com)
- **Response**: 200 OK with fast SSL handshake

### Problem Indicators  
- **No A records**: Domain not configured
- **Wrong nameservers**: DNS not delegated properly
- **5xx errors**: Squarespace server issues
- **SSL errors**: Certificate provisioning problems
- **Timeouts**: Network or configuration issues

## Browser-Specific Issues

### Safari Caching Problems
Safari aggressively caches DNS and can show stale results.

**Solutions:**
1. **DNS flush**: `sudo dscacheutil -flushcache`
2. **Private browsing**: Bypass all caches
3. **Network change**: Switch WiFi to force DNS refresh
4. **Explicit HTTPS**: Type `https://` to avoid redirect caching

### Cross-Browser Testing
Always test in multiple browsers:
- **Chrome**: Better dev tools, clearer error messages
- **Safari**: User's browser, shows real experience  
- **Mobile Safari**: Most restrictive caching behavior