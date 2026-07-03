import requests
import json

url = "http://localhost:3000/api/research"
data = {"companyName": "Systems Limited"}
headers = {"Content-Type": "application/json"}

print("Sending POST request to live local API: http://localhost:3000/api/research...")
try:
    response = requests.post(url, json=data, headers=headers)
    print(f"Status Code: {response.status_code}")
    res_data = response.json()
    print("Response JSON keys received:")
    print(list(res_data.keys()))
    if response.status_code == 200:
        print("\nSUCCESS! Here is the parsed data:")
        print(f"Company: {res_data.get('companyName')}")
        print(f"Location: {res_data.get('location')}")
        print(f"ICP Score: {res_data.get('icpScore')}/100")
        print(f"Competitors: {res_data.get('competitors')}")
        print(f"Contact Name: {res_data.get('contactName')}")
        print(f"Contact Title: {res_data.get('contactTitle')}")
        print(f"Contact LinkedIn: {res_data.get('contactLinkedin')}")
        print(f"Citations found: {len(res_data.get('citations', []))}")
        print(f"Saved to: {res_data.get('filename')}")
        
        # Print a snippet of the generated outreach
        email_pitch = res_data.get('emailPitch', '')
        print("\nCold Email Snippet:")
        print("\n".join(email_pitch.split("\n")[:10]) + "\n...")
    else:
        print(f"FAILED: {res_data}")
except Exception as e:
    print(f"Connection Error: {e}")
