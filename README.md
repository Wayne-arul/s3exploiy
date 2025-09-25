
# S3Exploiy - S3 Recon CLI Tool

A simple Python CLI tool to perform basic reconnaissance on Amazon S3 buckets using only the **domain name**.

---

## Features

- **Detect if content is served from S3**  
  By inspecting HTTP headers (`Server: AmazonS3`) or `x-amz-*` headers, the tool can tell if a domain is backed by an S3 bucket.

- **Identify bucket region**  
  Automatically checks for the `x-amz-bucket-region` header from common S3 endpoint formats to determine the bucket's AWS region.

- **List public files**  
  If the bucket is publicly accessible, it will parse the XML bucket listing and display all object keys.

- **Simple usage**  
  Only requires the domain/bucket name to perform all checks.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/s3exploiy.git
cd s3exploiy
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install as a CLI tool:

```bash
pip install -e .
```

---

## Usage

```bash
python s3exploiy.py flaws.cloud
```

Or, if installed as a CLI:

```bash
s3exploiy flaws.cloud
```

**What happens:**

1. Checks if the domain is served from S3.
    
2. Determines the bucket's region.
    
3. Lists files if the bucket is public.
    

---

## Requirements

- Python 3.7+
    
- `requests` library
    

```bash
pip install requests
```

---

## Notes

- Only works for buckets that allow public access or provide HTTP headers.
- Respect legal boundaries: only scan buckets you own or have permission to test.
    

---

## Author

Arul N V
