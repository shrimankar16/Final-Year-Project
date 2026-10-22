"""
Quick API Test Script
Tests all backend endpoints to verify functionality
"""

import requests
import json
import time

API_BASE = "http://localhost:5000"

def test_health():
    """Test health check endpoint"""
    print("1. Testing Health Check...")
    try:
        response = requests.get(f"{API_BASE}/", timeout=5)
        if response.status_code == 200:
            print("   ✓ Health check passed")
            print(f"   Response: {response.json()}")
            return True
        else:
            print(f"   ✗ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False

def test_scholarships():
    """Test get scholarships endpoint"""
    print("\n2. Testing Get Scholarships...")
    try:
        response = requests.get(f"{API_BASE}/api/scholarships?limit=5", timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"   ✓ Found {len(data['scholarships'])} scholarships")
                print(f"   Sample: {data['scholarships'][0]['name'][:50]}...")
                return True
        print(f"   ✗ Failed: {response.status_code}")
        return False
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False

def test_recommend():
    """Test recommendation endpoint"""
    print("\n3. Testing Recommendations...")
    try:
        profile = {
            "category": "SC",
            "income": "Below 1 Lakh",
            "qualification": "Graduate",
            "state": "Maharashtra"
        }
        response = requests.post(f"{API_BASE}/api/recommend", 
                               json=profile, 
                               timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"   ✓ Got {len(data['recommendations'])} recommendations")
                if data['recommendations']:
                    print(f"   Top match: {data['recommendations'][0]['name'][:50]}...")
                    print(f"   Score: {data['recommendations'][0].get('score', 'N/A'):.2f}%")
                return True
        print(f"   ✗ Failed: {response.status_code}")
        return False
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False

def test_statistics():
    """Test statistics endpoint"""
    print("\n4. Testing Statistics...")
    try:
        response = requests.get(f"{API_BASE}/api/stats", timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"   ✓ Total scholarships: {data['stats']['total_scholarships']}")
                print(f"   Categories: {len(data['stats']['by_category'])}")
                return True
        print(f"   ✗ Failed: {response.status_code}")
        return False
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False

def main():
    print("=" * 60)
    print("SCHOLARSHIP FINDER - API TEST SUITE")
    print("=" * 60)
    
    print("\nWaiting for backend to be ready...")
    time.sleep(2)
    
    results = []
    results.append(("Health Check", test_health()))
    results.append(("Get Scholarships", test_scholarships()))
    results.append(("Recommendations", test_recommend()))
    results.append(("Statistics", test_statistics()))
    
    print("\n" + "=" * 60)
    print("TEST RESULTS")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    print("-" * 60)
    print(f"Total: {passed}/{total} tests passed ({passed/total*100:.0f}%)")
    print("=" * 60)
    
    if passed == total:
        print("\n✓ All tests passed! Backend is working correctly.")
        return 0
    else:
        print(f"\n✗ {total - passed} test(s) failed. Please check the backend.")
        return 1

if __name__ == "__main__":
    import sys
    sys.exit(main())
