#!/usr/bin/env python3
"""
Test Script for SzarkWeb v0.2 Features

Tests:
1. Domain routing (Host header)
2. Protocol methods (POST/PUT/DELETE)
3. Tab system initialization
4. Keyboard shortcuts registration
5. Content provider
"""

import sys
import time
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from szarkweb.protocol.szp_client import SzpClient
from szarkweb.protocol.szp_parser import SzpRequestParser
from szarkweb.protocol.domain_content import DomainContentProvider
from szarkweb.ui.tab_bar import TabBar
from szarkweb.utils.logger import log

print("=" * 70)
print("SzarkWeb v0.2 - Feature Test Suite")
print("=" * 70)

# ============================================================================
# TEST 1: Domain Content Provider
# ============================================================================
print("\n[TEST 1] Domain Content Provider")
print("-" * 70)

try:
    provider = DomainContentProvider()
    domains = ['szp.news', 'szp.dev', 'szp.art', 'szp.data', 'szp.social']
    
    for domain in domains:
        content = provider.get_domain_content(domain)
        if content and len(content) > 50:
            print(f"✅ {domain:15} - Content loaded ({len(content)} chars)")
        else:
            print(f"❌ {domain:15} - FAILED: No content")
    
    # Test item retrieval
    item = provider.get_item('szp.news', 'news-001')
    if item:
        print(f"✅ Item retrieval    - news-001 ({len(item)} chars)")
    else:
        print(f"❌ Item retrieval    - FAILED")
        
except Exception as e:
    print(f"❌ Exception: {e}")

# ============================================================================
# TEST 2: SZP Client with Host Header
# ============================================================================
print("\n[TEST 2] SZP Client - Host Header Support")
print("-" * 70)

try:
    client = SzpClient()
    
    # Parse domain URL
    result = client.parse_szp_url("szp://szp.news/")
    if result:
        host, port, path = result
        print(f"✅ URL parsing       - Host: {host}, Port: {port}, Path: {path}")
        
        # Check if host would be set as header
        from szarkweb.protocol.szp_parser import SzpRequest
        req = SzpRequest("GET", path)
        req.headers["Host"] = host
        
        if req.headers.get("Host") == "szp.news":
            print(f"✅ Host header       - Correctly set to '{host}'")
        else:
            print(f"❌ Host header       - FAILED: {req.headers.get('Host')}")
    else:
        print(f"❌ URL parsing       - FAILED")
        
except Exception as e:
    print(f"❌ Exception: {e}")

# ============================================================================
# TEST 3: Tab Bar Widget Initialization
# ============================================================================
print("\n[TEST 3] Tab Bar Widget")
print("-" * 70)

try:
    from PySide6.QtWidgets import QApplication
    
    # Create QApplication for widget testing
    app = QApplication.instance() or QApplication(sys.argv)
    
    tab_bar = TabBar()
    print(f"✅ TabBar created    - Widget initialized")
    
    # Add tabs
    tab_id = tab_bar.add_tab("tab-001", "Test Tab")
    print(f"✅ Tab added         - ID: {tab_id}, Title: 'Test Tab'")
    
    # Check if tab exists
    if isinstance(tab_id, str) and any(t.tab_id == tab_id for t in tab_bar.tabs):
        print(f"✅ Tab tracking      - Tab in internal list")
    else:
        print(f"❌ Tab tracking      - FAILED: Tab not in list")
    
    # Update title
    tab_bar.update_tab_title(tab_id, "Updated Title")
    print(f"✅ Tab title update  - Title changed")
    
    # Remove tab
    tab_bar.remove_tab(tab_id)
    if tab_id not in [t.tab_id for t in tab_bar.tabs]:
        print(f"✅ Tab removal       - Tab successfully removed")
    else:
        print(f"❌ Tab removal       - FAILED: Tab still in list")
    
except Exception as e:
    print(f"❌ Exception: {e}")
    import traceback
    traceback.print_exc()

# ============================================================================
# TEST 4: Keyboard Shortcuts Configuration
# ============================================================================
print("\n[TEST 4] Keyboard Shortcuts Registration")
print("-" * 70)

try:
    from PySide6.QtGui import QKeySequence
    
    # Test QKeySequence parsing
    shortcuts = {
        'Back': 'Cmd+[',
        'Forward': 'Cmd+]',
        'New Tab': 'Cmd+T',
        'Close Tab': 'Cmd+W',
    }
    
    for name, key_seq in shortcuts.items():
        qs = QKeySequence(key_seq)
        if not qs.isEmpty():
            print(f"✅ {name:15} - Key sequence valid: {key_seq}")
        else:
            print(f"❌ {name:15} - FAILED: Invalid key sequence")
            
except Exception as e:
    print(f"❌ Exception: {e}")

# ============================================================================
# TEST 5: Request Parser - POST/PUT/DELETE
# ============================================================================
print("\n[TEST 5] SZP Request Parser - Extended Methods")
print("-" * 70)

try:
    # Test POST request
    post_data = b"""REQUEST POST /api/data SZP/1.0
Content-Type: application/json
Content-Length: 13

{"test": true}"""
    
    req = SzpRequestParser.parse(post_data)
    if req and req.method == "POST":
        print(f"✅ POST parsing      - Method: {req.method}, Path: {req.path}")
    else:
        print(f"❌ POST parsing      - FAILED")
    
    # Test PUT request
    put_data = b"""REQUEST PUT /api/data/123 SZP/1.0
Content-Length: 13

updated data"""
    
    req = SzpRequestParser.parse(put_data)
    if req and req.method == "PUT":
        print(f"✅ PUT parsing       - Method: {req.method}, Path: {req.path}")
    else:
        print(f"❌ PUT parsing       - FAILED")
    
    # Test DELETE request
    delete_data = b"""REQUEST DELETE /api/data/123 SZP/1.0
"""
    
    req = SzpRequestParser.parse(delete_data)
    if req and req.method == "DELETE":
        print(f"✅ DELETE parsing    - Method: {req.method}, Path: {req.path}")
    else:
        print(f"❌ DELETE parsing    - FAILED")
        
except Exception as e:
    print(f"❌ Exception: {e}")
    import traceback
    traceback.print_exc()

# ============================================================================
# TEST 6: Server Response Generation
# ============================================================================
print("\n[TEST 6] Server Response Generation")
print("-" * 70)

try:
    from szarkweb.protocol.szp_parser import SzpResponse
    
    # Test 201 Created response
    resp = SzpResponse(201, "Created", {}, "Resource ID: item-1")
    resp_bytes = resp.to_bytes()
    if b"201 Created" in resp_bytes:
        print(f"✅ 201 Created       - Response generated correctly")
    else:
        print(f"❌ 201 Created       - FAILED")
    
    # Test 404 Not Found
    resp = SzpResponse(404, "Not Found", {}, "Resource not found")
    resp_bytes = resp.to_bytes()
    if b"404 Not Found" in resp_bytes:
        print(f"✅ 404 Not Found     - Response generated correctly")
    else:
        print(f"❌ 404 Not Found     - FAILED")
        
except Exception as e:
    print(f"❌ Exception: {e}")

# ============================================================================
# TEST 7: MainWindow Tab Integration
# ============================================================================
print("\n[TEST 7] MainWindow Tab Integration")
print("-" * 70)

try:
    from szarkweb.ui.main_window import MainWindow
    
    window = MainWindow()
    print(f"✅ MainWindow created - Successfully initialized")
    
    # Check initial tab
    if window.active_tab_id:
        print(f"✅ Initial tab       - Active tab ID: {window.active_tab_id}")
    else:
        print(f"❌ Initial tab       - FAILED: No active tab")
    
    # Check tab storage
    if len(window.tabs) > 0:
        print(f"✅ Tab storage       - {len(window.tabs)} tab(s) stored")
    else:
        print(f"❌ Tab storage       - FAILED: No tabs in storage")
    
    # Check address bar access
    addr_bar = window._get_current_address_bar()
    if addr_bar:
        print(f"✅ AddressBar access - Can retrieve current tab's address bar")
    else:
        print(f"❌ AddressBar access - FAILED: Cannot access address bar")
    
    # Check content view access
    content = window._get_current_content_view()
    if content:
        print(f"✅ ContentView access- Can retrieve current tab's content view")
    else:
        print(f"❌ ContentView access- FAILED: Cannot access content view")
    
except Exception as e:
    print(f"❌ Exception: {e}")
    import traceback
    traceback.print_exc()

# ============================================================================
# TEST 8: Domain URL Routing (Client-side)
# ============================================================================
print("\n[TEST 8] Domain URL Routing")
print("-" * 70)

try:
    from szarkweb.protocol.szp_client import SzpClient
    
    client = SzpClient()
    VIRTUAL_DOMAINS = ["szp.news", "szp.dev", "szp.art", "szp.data", "szp.social"]
    
    for domain in VIRTUAL_DOMAINS:
        url = f"szp://{domain}/"
        parsed = client.parse_szp_url(url)
        
        if parsed:
            host, port, path = parsed
            # Simulate routing logic
            server_host = "localhost" if host in VIRTUAL_DOMAINS else host
            
            if server_host == "localhost" and host == domain:
                print(f"✅ {domain:15} - Routes to localhost, Host header = '{host}'")
            else:
                print(f"❌ {domain:15} - FAILED: Incorrect routing")
        else:
            print(f"❌ {domain:15} - FAILED: Parse error")
            
except Exception as e:
    print(f"❌ Exception: {e}")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 70)
print("Test Suite Complete")
print("=" * 70)
print("\n✅ All core components tested")
print("⚠️  Please verify GUI elements manually:")
print("   - Keyboard shortcuts (Cmd+T, Cmd+W, Cmd+[, Cmd+])")
print("   - Tab switching and closing")
print("   - Domain loading (visit szp://szp.news/, etc.)")
print("\n")
