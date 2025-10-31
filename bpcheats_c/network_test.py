#!/usr/bin/env python3
"""
Network Connectivity Test for C Code Generator
Tests if the system can reach the required API endpoints
"""

import requests
import socket
from urllib.parse import urlparse

def test_basic_connectivity():
    """Test basic internet connectivity"""
    print("1. Testing basic internet connectivity...")
    
    test_urls = [
        "https://www.google.com",
        "https://httpbin.org/ip",
        "https://www.github.com"
    ]
    
    for url in test_urls:
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                print(f"   [OK] {url} - Reachable")
                return True
        except Exception as e:
            print(f"   [FAIL] {url} - {str(e)}")
    
    print("   [ERROR] No basic internet connectivity")
    return False

def test_dns_resolution():
    """Test DNS resolution for API endpoints"""
    print("\n2. Testing DNS resolution for API endpoints...")
    
    api_hosts = [
        "api.together.xyz",
        "openrouter.ai", 
        "generativelanguage.googleapis.com",
        "api.openai.com"
    ]
    
    dns_working = False
    for host in api_hosts:
        try:
            ip = socket.gethostbyname(host)
            print(f"   [OK] {host} -> {ip}")
            dns_working = True
        except socket.gaierror as e:
            print(f"   [FAIL] {host} - DNS resolution failed: {e}")
    
    return dns_working

def test_api_endpoints():
    """Test connectivity to API endpoints"""
    print("\n3. Testing API endpoint connectivity...")
    
    api_urls = [
        "https://api.together.xyz",
        "https://openrouter.ai", 
        "https://generativelanguage.googleapis.com",
        "https://api.openai.com"
    ]
    
    api_reachable = False
    for url in api_urls:
        try:
            response = requests.get(url, timeout=10)
            print(f"   [OK] {url} - Status: {response.status_code}")
            api_reachable = True
        except requests.exceptions.ConnectionError as e:
            print(f"   [FAIL] {url} - Connection error: {e}")
        except requests.exceptions.Timeout:
            print(f"   [FAIL] {url} - Timeout")
        except Exception as e:
            print(f"   [FAIL] {url} - {str(e)}")
    
    return api_reachable

def diagnose_network_issues():
    """Diagnose common network issues"""
    print("\n4. Network diagnosis:")
    
    # Check if behind corporate firewall
    try:
        response = requests.get("https://httpbin.org/ip", timeout=5)
        ip_info = response.json()
        print(f"   Your IP: {ip_info.get('origin', 'Unknown')}")
    except:
        print("   Cannot determine IP address")
    
    # Check common proxy indicators
    proxy_env_vars = ['HTTP_PROXY', 'HTTPS_PROXY', 'http_proxy', 'https_proxy']
    proxy_found = False
    for var in proxy_env_vars:
        import os
        if os.environ.get(var):
            print(f"   Proxy detected: {var}={os.environ[var]}")
            proxy_found = True
    
    if not proxy_found:
        print("   No proxy environment variables detected")

def provide_solutions():
    """Provide solutions based on test results"""
    print("\n" + "="*60)
    print("SOLUTIONS:")
    print("="*60)
    
    print("\n1. IMMEDIATE FIXES TO TRY:")
    print("   • Try from a different network (mobile hotspot, home WiFi)")
    print("   • Disable firewall/antivirus temporarily and test")
    print("   • Use VPN service to bypass network restrictions")
    
    print("\n2. NETWORK CONFIGURATION:")
    print("   • Change DNS servers to 8.8.8.8 and 8.8.4.4 (Google)")
    print("   • Or use 1.1.1.1 and 1.0.0.1 (Cloudflare)")
    
    print("\n3. IF ON CORPORATE/SCHOOL NETWORK:")
    print("   • Contact IT to whitelist these domains:")
    print("     - api.together.xyz")
    print("     - openrouter.ai") 
    print("     - generativelanguage.googleapis.com")
    print("     - api.openai.com")
    
    print("\n4. ALTERNATIVE TESTING:")
    print("   • Run offline demo: python offline_demo.py")
    print("   • This shows the application logic works correctly")

def main():
    """Run complete network diagnostic"""
    print("=== Network Connectivity Test ===")
    print("Testing connectivity to C Code Generator API endpoints...")
    print()
    
    basic_ok = test_basic_connectivity()
    dns_ok = test_dns_resolution()
    api_ok = test_api_endpoints()
    
    diagnose_network_issues()
    
    print("\n" + "="*60)
    print("TEST SUMMARY:")
    print("="*60)
    print(f"Basic Internet: {'[OK]' if basic_ok else '[FAILED]'}")
    print(f"DNS Resolution: {'[OK]' if dns_ok else '[FAILED]'}")
    print(f"API Endpoints:  {'[OK]' if api_ok else '[FAILED]'}")
    
    if not (basic_ok and dns_ok and api_ok):
        print("\n[RESULT] Network connectivity issues detected.")
        print("The C Code Generator cannot reach API servers.")
        provide_solutions()
    else:
        print("\n[RESULT] Network connectivity is working!")
        print("The C Code Generator should work normally.")

if __name__ == "__main__":
    main()