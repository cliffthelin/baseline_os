#!/usr/bin/env python3
import json
import os
import sys
import difflib
import urllib.request
import urllib.error

def fetch_url(url):
    try:
        req = urllib.request.Request(
            url, 
            data=None, 
            headers={
                'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
            }
        )
        with urllib.request.urlopen(req) as response:
            return response.read().decode('utf-8')
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

def main():
    manifest_path = "docs/utils/doc_sources.json"
    if len(sys.argv) > 1:
        manifest_path = sys.argv[1]

    if not os.path.exists(manifest_path):
        print(f"Manifest not found: {manifest_path}")
        sys.exit(1)

    with open(manifest_path, 'r') as f:
        sources = json.load(f)

    for local_path, url in sources.items():
        print(f"Processing {local_path} <- {url}")
        
        new_content = fetch_url(url)
        if new_content is None:
            continue

        local_abs_path = os.path.abspath(local_path)
        os.makedirs(os.path.dirname(local_abs_path), exist_ok=True)

        if os.path.exists(local_abs_path):
            with open(local_abs_path, 'r') as f:
                old_content = f.read()
            
            if old_content != new_content:
                print(f"  Content changed. Generating diff...")
                diff = difflib.unified_diff(
                    old_content.splitlines(keepends=True),
                    new_content.splitlines(keepends=True),
                    fromfile=local_path,
                    tofile=url
                )
                diff_text = "".join(diff)
                
                diff_path = local_abs_path + ".diff"
                with open(diff_path, 'w') as f:
                    f.write(diff_text)
                print(f"  Diff saved to {diff_path}")
                
                with open(local_abs_path, 'w') as f:
                    f.write(new_content)
                print(f"  Updated {local_path}")
            else:
                print("  No changes.")
        else:
            print(f"  Creating new file {local_path}")
            with open(local_abs_path, 'w') as f:
                f.write(new_content)

if __name__ == "__main__":
    main()
