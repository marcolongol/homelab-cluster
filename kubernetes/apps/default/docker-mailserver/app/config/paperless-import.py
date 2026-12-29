#!/usr/bin/python3
"""Save the attachments of a trusted message in the Paperless consume folder."""
import os
import re
import sys
from email import message_from_binary_file, policy
from pathlib import Path

INCOMING = Path("/paperless/incoming")
SENDERS = Path("/paperless/senders")
HOSTNAME = "mail.${SECRET_DOMAIN}"
EXTENSIONS = set(
    ".pdf .png .jpg .jpeg .tif .tiff .gif .bmp .webp .heic .txt .csv .rtf"
    " .doc .docx .xls .xlsx .ppt .pptx .odt .ods .odp .eml".split()
)
SIGNATURES = {"application/pgp-signature", "application/pkcs7-signature", "application/x-pkcs7-signature"}


def sender(msg):
    headers = msg.get_all("From", [])
    if len(headers) != 1 or len(headers[0].addresses) != 1:
        return None
    return headers[0].addresses[0].addr_spec.lower()


def is_genuine(msg, address):
    # Postfix keeps this header only for mail from outside; ours needed a login.
    if not any(re.search(r"\(Postfix\)\s+with\s+E?SMTP", str(h)) for h in msg.get_all("Received", [])):
        return True
    results = [str(h) for h in msg.get_all("Authentication-Results", [])]
    results = [r for r in results if r.split(";")[0].strip().lower() == HOSTNAME]
    if len(results) != 1:
        return False
    dmarc = [part.split() for part in results[0].split(";") if part.strip().startswith("dmarc=")]
    domain = "header.from=" + address.rpartition("@")[2]
    return len(dmarc) == 1 and dmarc[0][0] == "dmarc=pass" and domain in dmarc[0]


def tags(subject):
    found = re.findall(r"(?<!\S)#([\w-]*[^\W\d_][\w-]*)", subject)
    return list({t.lower(): t[:100] for t in found}.values())


def attachments(msg):
    html = msg.get_body(("html",))
    html = html.get_content() if html else ""
    for part in msg.walk():
        name = part.get_filename()
        if part.is_multipart() or not name or part.get_content_type() in SIGNATURES:
            continue
        cid = (part.get("Content-ID") or "").strip("<> ")
        if part.get_content_maintype() == "image" and cid and f"cid:{cid}" in html:
            continue
        yield name, part.get_payload(decode=True)


def save(folder, name, data):
    stem, ext = os.path.splitext(re.sub(r"[\x00-\x1f\x7f/\\]", "_", name))
    stem = stem.strip(". ").encode()[:150].decode(errors="ignore") or "attachment"
    partial = folder / f"{stem}.{os.getpid()}.part"
    partial.write_bytes(data)
    target, n = folder / f"{stem}{ext}", 1
    while target.exists():
        n += 1
        target = folder / f"{stem}-{n}{ext}"
    partial.rename(target)


def main():
    msg = message_from_binary_file(sys.stdin.buffer, policy=policy.default)
    address = sender(msg)
    if address not in SENDERS.read_text().lower().split() or not is_genuine(msg, address):
        sys.exit("paperless-import: sender not accepted")

    folder = INCOMING
    for tag in tags(msg.get("Subject", "")):
        folder = folder / tag
    folder.mkdir(parents=True, exist_ok=True)

    saved, skipped = 0, 0
    for name, data in attachments(msg):
        if data and os.path.splitext(name)[1].lower() in EXTENSIONS:
            save(folder, name, data)
            saved += 1
        else:
            skipped += 1
    if skipped or not saved:
        sys.exit(f"paperless-import: {saved} saved, {skipped} not supported")


if __name__ == "__main__":
    main()
