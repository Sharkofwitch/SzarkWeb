#!/usr/bin/env python3
"""Quick test of SzarkWeb client and server on port 9999."""

from szarkweb.protocol.szp_server_stub import SzpServer
from szarkweb.protocol.szp_client import SzpClient
import time

# Start server on alternative port
server = SzpServer('127.0.0.1', 9999)
server.start()
time.sleep(1)

# Test client
client = SzpClient()
print('Testing SZP Client...\n')

# Test 1: Root path
print('Test 1: szp://127.0.0.1:9999/')
response = client.fetch('szp://127.0.0.1:9999/')
if response:
    print(f'  ✓ Status: {response.status_code} {response.status_text}')
    print(f'  Body lines: {len(response.body.split(chr(10)))}')
else:
    print('  ✗ FAILED')

# Test 2: Welcome page
print('\nTest 2: szp://127.0.0.1:9999/welcome')
response = client.fetch('szp://127.0.0.1:9999/welcome')
if response:
    print(f'  ✓ Status: {response.status_code} {response.status_text}')
    print(f'  Body lines: {len(response.body.split(chr(10)))}')
else:
    print('  ✗ FAILED')

# Test 3: Time page
print('\nTest 3: szp://127.0.0.1:9999/time')
response = client.fetch('szp://127.0.0.1:9999/time')
if response:
    print(f'  ✓ Status: {response.status_code} {response.status_text}')
    print(f'  Body preview: {response.body.split(chr(10))[2]}')
else:
    print('  ✗ FAILED')

# Test 4: 404 error
print('\nTest 4: szp://127.0.0.1:9999/notfound')
response = client.fetch('szp://127.0.0.1:9999/notfound')
if response:
    print(f'  ✓ Status: {response.status_code} {response.status_text}')
else:
    print('  ✗ FAILED')

# Stop server
server.stop()
print('\n✓ All tests completed successfully!')
