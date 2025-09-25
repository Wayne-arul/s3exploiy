#!/usr/bin/env python3
import re
import requests
import xml.etree.ElementTree as ET
import argparse

# regex for error based s3 detection
S3_ERROR_RE = re.compile(r'<Error>.*<(Code|Message)>(NoSuchBucket|AccessDenied)', re.I | re.S)

def S3Check(url):
    try:
        response = requests.get(url, allow_redirects=True)
        # print(response.text)
        # print("hii")
    except Exception as e:
        print(f"[-] Error fetching {url}: {e}")
        return False

    headers = {}
    for key, value in response.headers.items():
        lower_key = key.lower()
        headers[lower_key] = value
        # print(value)

    server_is_amazons3 = False
    if "server" in headers:
        if "amazons3" in headers["server"].lower():
            server_is_amazons3 = True

    has_x_amz_header = False
    for headerName in headers.keys():
        if headerName.startswith("x-amz-"):
            has_x_amz_header = True
            break

    bodyText = response.text if response.text else ""
    # print(bodyText) 
    s3_xml_error_in_body = False
    if S3_ERROR_RE.search(bodyText):
        s3_xml_error_in_body = True

    results = {
        "server_is_amazons3": server_is_amazons3,
        "has_x_amz_header": has_x_amz_header,
        "s3_xml_error_in_body": s3_xml_error_in_body,
        "status_code": response.status_code,
    }
    # print(s3_xml_error_in_body)
    # print(results)

    for key, value in results.items():
        if value == True:
            print("[+] Content served from S3")
            return True

    print("[-] Content not served from S3")
    exit()


# s3 endpoints to check
s3_formats = [
    "https://{bucket}.s3.amazonaws.com/",
    "https://s3.amazonaws.com/{bucket}/",
    "http://{bucket}.s3-website.amazonaws.com/",
    "https://{bucket}.s3-accelerate.amazonaws.com/",
    "https://{bucket}.s3-accelerate.dualstack.amazonaws.com/",
]

def find_bucket_region(bucketName):
    for fmt in s3_formats:
        url = fmt.format(bucket=bucketName)
        try:
            r = requests.head(url, timeout=5)
            if "x-amz-bucket-region" in r.headers:
                return r.headers["x-amz-bucket-region"], url
        except Exception:
            continue
    return None, None


def list_public_bucket(bucket_name):
    url = f"http://{bucket_name}.s3.amazonaws.com/"
    r = requests.get(url)

    if r.status_code != 200:
        print(f"[-] Cannot list objects {r.status_code}")
        return

    root = ET.fromstring(r.text)
    # print(root)
    ns = {"s3": "http://s3.amazonaws.com/doc/2006-03-01/"}

    print("[+] Objects in bucket:")
    for contents in root.findall("s3:Contents", ns):
        key = contents.find("s3:Key", ns).text
        print("   -", key)


def main():
    parser = argparse.ArgumentParser(description="Simple S3 bucket recon tool")
    parser.add_argument("domain", help="domain(e.g.flaws.cloud)")
    args = parser.parse_args()

    bucket = args.domain

    # here we do S3 check
    target_url = f"http://{bucket}/"
    S3Check(target_url)

    # Finding region
    region, endpoint = find_bucket_region(bucket)
    if region:
        print(f"[+] Bucket region: {region} (from {endpoint})")
    else:
        print("[-] Region not found in headers")

    # Try listing
    list_public_bucket(bucket)


if __name__ == "__main__":
    main()


# Usage
# s3exploiy flaws.cloud

