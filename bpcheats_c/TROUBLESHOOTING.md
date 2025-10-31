# Troubleshooting Network Issues

## Problem: "Failed to resolve" DNS Errors

The error you're seeing indicates network connectivity issues:
```
Failed to resolve 'api.together.xyz'
Failed to resolve 'openrouter.ai' 
Failed to resolve 'generativelanguage.googleapis.com'
```

## Possible Causes & Solutions:

### 1. **Internet Connection Issues**
- **Check**: Verify you have internet access
- **Test**: Try opening these URLs in your browser:
  - https://api.together.xyz
  - https://openrouter.ai
  - https://generativelanguage.googleapis.com
- **Fix**: Ensure stable internet connection

### 2. **Corporate/School Network Restrictions**
- **Issue**: Many corporate/school networks block API endpoints
- **Fix**: Try from a different network (home WiFi, mobile hotspot)
- **Alternative**: Ask IT to whitelist the API domains

### 3. **Firewall/Antivirus Blocking**
- **Issue**: Security software may block API requests
- **Fix**: Temporarily disable firewall/antivirus and test
- **Alternative**: Add Python/script to firewall exceptions

### 4. **DNS Resolution Problems**
- **Issue**: DNS server can't resolve API hostnames
- **Fix**: Try changing DNS servers:
  - Google DNS: 8.8.8.8, 8.8.4.4
  - Cloudflare DNS: 1.1.1.1, 1.0.0.1

### 5. **Proxy Settings**
- **Issue**: Network requires proxy configuration
- **Fix**: Configure proxy in your network settings
- **Alternative**: Use proxy-aware requests in Python

## Quick Tests:

### Test 1: Basic Connectivity
```bash
ping google.com
```

### Test 2: API Endpoint Access
```bash
curl https://api.together.xyz
```

### Test 3: Python Network Test
```python
import requests
try:
    response = requests.get('https://httpbin.org/ip', timeout=10)
    print("Network OK:", response.json())
except Exception as e:
    print("Network Error:", e)
```

## Workarounds:

### Option 1: Use Different Network
- Try mobile hotspot
- Use home WiFi instead of work/school network
- Test from different location

### Option 2: Use VPN
- Connect to VPN service
- Try different VPN servers
- Some VPNs bypass network restrictions

### Option 3: Use Offline Mode
Run the offline demo to test the application logic:
```bash
python offline_demo.py
```

## If Nothing Works:

The issue is likely network-related, not with the code. The application works correctly but can't reach the API servers due to network restrictions. Try:

1. **Different network environment**
2. **Contact network administrator** 
3. **Use mobile data/hotspot**
4. **Try from home network**

The code itself is working correctly - it's a connectivity issue that needs to be resolved at the network level.