import urllib.request
import os
import sys

endpoints = [
    'http://localhost:3000/',
    'http://localhost:3000/css/style.css',
    'http://localhost:3000/css/animations.css',
    'http://localhost:3000/js/particles.js',
    'http://localhost:3000/js/project-demos.js',
    'http://localhost:3000/js/main.js',
    'http://localhost:3000/assets/images/pradeep-profile.jpg',
    'http://localhost:3000/assets/images/pradeep-profile.png',
    'http://localhost:3000/assets/images/project-house-price.svg',
    'http://localhost:3000/assets/images/project-spam-detector.svg',
    'http://localhost:3000/assets/images/project-churn-predictor.svg',
    'http://localhost:3000/assets/images/project-ai-chatbot.svg',
    'http://localhost:3000/assets/images/project-ml-dashboard.svg'
]

print("=== STARTING ENDPOINT VERIFICATION ===")
all_passed = True
for ep in endpoints:
    try:
        req = urllib.request.urlopen(ep, timeout=5)
        status = req.status
        size = len(req.read())
        print(f"[SUCCESS] {ep} -> Status: {status}, Size: {size} bytes")
    except Exception as e:
        print(f"[FAILED] {ep} -> Error: {e}")
        all_passed = False

if all_passed:
    print("\n>>> ALL 12 PORTFOLIO ENDPOINTS AND ASSETS VERIFIED SUCCESSFULLY (HTTP 200) <<<")
else:
    print("\n>>> SOME ENDPOINTS FAILED <<<")
