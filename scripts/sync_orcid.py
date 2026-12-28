#!/usr/bin/env python3
import hashlib
import json
import os
import re
import requests

ORCID_ID = "0000-0002-7311-862X"
BIB_FILE = "_bibliography/papers.bib"

def get_existing_dois():
    if not os.path.exists(BIB_FILE):
        return set()
    
    with open(BIB_FILE, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Simple regex to find doi fields
    # Matches: doi = {10.something}, with or without a https://doi.org/ prefix
    dois = re.findall(r'\bdoi\s*=\s*[\{"]\s*(?:https?://(?:dx\.)?doi\.org/)?(10\.[^\}"]+)[\}"]', content, re.IGNORECASE)
    # also extract from url fields just in case: url = {https://doi.org/10...}
    urls = re.findall(r'url\s*=\s*[\{"]https?://(?:dx\.)?doi\.org/(10\.[^\}"]+)[\}"]', content, re.IGNORECASE)
    
    all_dois = {normalize_doi(d) for d in dois + urls if normalize_doi(d)}
    return all_dois


def normalize_doi(value):
    if not value:
        return ""
    value = value.strip()
    value = re.sub(r'^https?://(?:dx\.)?doi\.org/', '', value, flags=re.I)
    value = re.sub(r'^doi:\s*', '', value, flags=re.I)
    return value.rstrip('.)').casefold()


def normalize_title(value):
    value = re.sub(r'[\{\}\\]', '', value or "")
    value = re.sub(r'[^a-zA-Z0-9\u00c0-\u024f]+', ' ', value)
    return " ".join(value.casefold().split())




def get_existing_keys():
    if not os.path.exists(BIB_FILE):
        return set()

    with open(BIB_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    return {
        key.lower()
        for key in re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", content)
    }

def get_orcid_works():
    url = f"https://pub.orcid.org/v3.0/{ORCID_ID}/works"
    headers = {"Accept": "application/json"}
    try:
        response = requests.get(url, headers=headers, timeout=(5, 20))
    except requests.RequestException as error:
        print(f"ORCID could not be reached: {error}")
        return []
    if response.status_code != 200:
        print(f"Failed to fetch ORCID: {response.status_code}")
        return []
    
    data = response.json()
    dois = []
    
    for group in data.get("group", []):
        for work_summary in group.get("work-summary", []):
            ext_ids = work_summary.get("external-ids", {}).get("external-id", [])
            for ext_id in ext_ids:
                if ext_id.get("external-id-type") == "doi":
                    doi_val = ext_id.get("external-id-value")
                    if doi_val:
                        dois.append(normalize_doi(doi_val))
                        break # Only need one DOI per work
    return list(set(dois))

def get_bibtex_from_doi(doi):
    doi = normalize_doi(doi)
    url = f"https://doi.org/{doi}"
    headers = {"Accept": "application/x-bibtex"}
    try:
        response = requests.get(url, headers=headers, timeout=(5, 20))
    except requests.RequestException as error:
        print(f"BibTeX DOI request failed: {error}")
        response = None
    if response is not None and response.status_code == 200:
        return response.text
    
    # Fallback to crossref api
    crossref_url = f"https://api.crossref.org/works/{doi}/transform/application/x-bibtex"
    try:
        response = requests.get(crossref_url, timeout=(5, 20))
    except requests.RequestException as error:
        print(f"Crossref request failed: {error}")
        return None
    if response.status_code == 200:
        return response.text
        
    print(f"Failed to fetch BibTeX for DOI: {doi}")
    return None

# Citation keys must be a single bare token. Crossref sometimes returns a key
# built from the title, which then carries commas and spaces and produces an
# entry that no BibTeX parser can read. Entries without a title or an author
# are almost always bad metadata rather than a real publication, so they are
# rejected instead of being appended to the bibliography.
KEY_SAFE = re.compile(r"[^A-Za-z0-9_.-]")
# The citation key runs from "@type{" up to the first real "field=" pair.
FIRST_FIELD = re.compile(r"(\w+)\s*=\s*[{\"0-9]")


# Crossref writes months as bare words such as "June" or "Sept". BibTeX only
# defines the three-letter macros, so anything else breaks the parser.
MONTH_FIELD = re.compile(
    r"\b(month\s*=\s*)(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*(?=\s*[,}\n])", re.I
)


def normalise_month(body):
    return MONTH_FIELD.sub(lambda m: m.group(1) + m.group(2).lower(), body)


def sanitise_entry(bibtex, used_keys=None):
    """Return (cleaned_entry, problem). problem is None when the entry is usable."""
    match = re.match(r"@(\w+)\s*\{(.*)$", bibtex, re.S)
    if not match:
        return None, "not a BibTeX entry"
    entry_type, rest = match.group(1), match.group(2)

    field = FIRST_FIELD.search(rest)
    if not field:
        return None, "no fields in the record"

    # Everything before the first field is the key, however many commas
    # Crossref crammed into it.
    key_region = rest[: field.start()].rstrip().rstrip(",")
    body = normalise_month(rest[field.start():])

    safe_key = KEY_SAFE.sub("_", key_region.strip()).rstrip("_")
    safe_key = re.sub(r"_{2,}", "_", safe_key)
    if not safe_key.strip("_"):
        return None, "empty citation key"
    if len(safe_key) > 60:
        safe_key = safe_key[:60].rstrip("_")

    if used_keys is not None:
        key = safe_key
        if key.lower() in used_keys:
            doi_match = re.search(r"\bdoi\s*=\s*[{\"']([^}\"']+)", body, re.I)
            suffix_source = doi_match.group(1) if doi_match else key
            suffix = hashlib.sha256(suffix_source.lower().encode("utf-8")).hexdigest()[:8]
            key = f"{safe_key[:51].rstrip('_')}_{suffix}"
            counter = 2
            while key.lower() in used_keys:
                key = f"{safe_key[:48].rstrip('_')}_{suffix}_{counter}"
                counter += 1
        safe_key = key
        used_keys.add(safe_key.lower())

    if not re.search(r"\btitle\s*=", body, re.I):
        return None, "no title field in the Crossref record"
    if not re.search(r"\bauthor\s*=", body, re.I):
        return None, "no author field in the Crossref record"

    return f"@{entry_type}{{{safe_key}, {body}", None


def main():
    print(f"Fetching existing DOIs from {BIB_FILE}...")
    existing_dois = get_existing_dois()
    print(f"Found {len(existing_dois)} existing DOIs.")
    existing_keys = get_existing_keys()
    print(f"Found {len(existing_keys)} existing citation keys.")

    print(f"Fetching works from ORCID ({ORCID_ID})...")
    orcid_dois = get_orcid_works()
    print(f"Found {len(orcid_dois)} DOIs on ORCID.")

    new_dois = [normalize_doi(d) for d in orcid_dois if normalize_doi(d) not in existing_dois]
    new_dois = list(dict.fromkeys(new_dois))
    print(f"Found {len(new_dois)} new DOIs to fetch.")

    if not new_dois:
        print("No new publications to add.")
        return

    new_bibtex_entries = []
    rejected = []
    for i, doi in enumerate(new_dois, 1):
        print(f"[{i}/{len(new_dois)}] Fetching BibTeX for {doi}...")
        bibtex = get_bibtex_from_doi(doi)
        if not bibtex:
            rejected.append((doi, "no BibTeX returned"))
            continue
        cleaned, problem = sanitise_entry(bibtex.strip(), existing_keys)
        if problem:
            print(f"    skipped: {problem}")
            rejected.append((doi, problem))
            continue
        new_bibtex_entries.append(cleaned)

    if rejected:
        print("\nThe following DOIs were skipped and need to be added by hand:")
        for doi, why in rejected:
            print(f"  {doi} - {why}")

    if new_bibtex_entries:
        print(f"Appending {len(new_bibtex_entries)} new entries to {BIB_FILE}...")
        with open(BIB_FILE, "a", encoding="utf-8") as f:
            f.write("\n\n" + "\n\n".join(new_bibtex_entries) + "\n")
        print("Done!")
    else:
        print("Could not fetch any new BibTeX entries.")

if __name__ == "__main__":
    main()
