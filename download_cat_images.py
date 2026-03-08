import csv
import os
import re
import requests
from collections import Counter

CSV_PATH = "/Users/anastasiiamorozova/Downloads/nicar-sveltekit-app-main/dataset_instagram-scraper_2026-03-08_01-13-32-209.csv"
OUTPUT_DIR = "/Users/anastasiiamorozova/Downloads/nicar-sveltekit-app-main/instagram_cats"

# Common English words that are NOT cat names — reject if extracted name is one of these
NOT_A_NAME = {
    "Come", "How", "What", "When", "Where", "Why", "Who",
    "Overnight", "Today", "Tomorrow", "Yesterday",
    "Happy", "Labor", "Day",
    "Prospect", "Heights", "Republic", "Brooklyn", "City",
    "Another", "Foster", "Rescue", "Adoption", "Update",
    "Photo", "Image", "Post", "Story", "Instagram",
    "Cat", "Cats", "Kitten", "Kittens", "Dog", "Dogs",
    "Love", "Home", "Family", "Friend", "Help", "Care",
    "Little", "Big", "Sweet", "Baby", "Boy", "Girl",
    "Here", "There", "Now", "Then", "First", "Last",
}

# Words to ignore when extracting names
STOPWORDS = {
    "I", "A", "An", "The", "He", "She", "His", "Her", "They", "We", "You",
    "It", "Is", "Are", "Was", "Has", "Have", "But", "And", "Or", "So",
    "We've", "He's", "She's", "It's", "That", "This", "From", "With",
    "Just", "Also", "Still", "After", "Back", "About", "There", "Our",
    "All", "Both", "One", "Two", "Any", "For", "Not", "No", "In",
    "At", "On", "Of", "To", "By", "Up", "Out", "As", "Be",
    "Adopt", "Meet", "Quick", "Super", "Such", "Very", "Pretty",
    "Please", "Thank", "Update", "Happy", "Great", "Good", "Now",
    "Still", "Always", "Ready", "Help", "Need", "New", "Last",
    "DM", "NYC", "URGENT", "NEEDED", "FOSTER", "FIP",
    "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday",
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
    "Brooklyn", "Manhattan", "Queens", "Bronx", "York", "City",
    "Pawboost", "Instagram", "Prospect", "Heights",
}

def extract_cat_name(caption, alt=""):
    text = caption or alt or ""

    # Pattern 1: "Adopt Name!" or "Meet Name!" at start
    m = re.match(r'^(?:Adopt|Meet|Introducing)\s+([A-Z][a-zA-Z]+(?:\s+[A-Z][a-zA-Z]+)?)\b', text)
    if m:
        return m.group(1)

    # Pattern 2: "Name!" as first word (exclamation emphasis)
    m = re.match(r'^([A-Z][a-zA-Z]+(?:\s+[A-Z][a-zA-Z]+)?)!', text)
    if m:
        candidate = m.group(1)
        if candidate not in STOPWORDS:
            return candidate

    # Pattern 3: "Quick/Little/Big Name update" at start
    m = re.match(r'^(?:Quick|Little|Big|Sweet|Poor|Dear)\s+([A-Z][a-zA-Z]+(?:\s+[A-Z][a-zA-Z]+)?)\s+(?:update|is|was|has)', text, re.IGNORECASE)
    if m:
        candidate = m.group(1)
        if candidate not in STOPWORDS:
            return candidate

    # Pattern 4: "his/her name is Name"
    m = re.search(r"(?:his|her|their)\s+name\s+is\s+([A-Z][a-zA-Z]+(?:\s+[A-Z][a-zA-Z]+)?)", text, re.IGNORECASE)
    if m:
        return m.group(1).title()

    # Pattern 5: count capitalized words/phrases — most frequent is likely the cat's name
    # Find all capitalized single words or two-word combos
    words = re.findall(r'\b([A-Z][a-z]{1,14}(?:\s+[A-Z][a-z]{1,14})?)\b', text)
    filtered = [w for w in words if w not in STOPWORDS and not w[0].isdigit()]
    if filtered:
        freq = Counter(filtered)
        # Pick most common, prefer multi-word names
        top = freq.most_common(5)
        # Prefer names that appear more than once
        recurring = [(name, count) for name, count in top if count > 1]
        if recurring:
            return recurring[0][0]
        # Otherwise take the most common capitalized word
        if top:
            return top[0][0]

    return None


def sanitize_filename(name):
    name = re.sub(r'[^\w\s-]', '', name)
    name = re.sub(r'\s+', '_', name.strip())
    return name[:50]


def download_image(url, filepath):
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(url, headers=headers, timeout=15)
    r.raise_for_status()
    with open(filepath, "wb") as f:
        f.write(r.content)


os.makedirs(OUTPUT_DIR, exist_ok=True)

with open(CSV_PATH, encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    rows = [r for r in reader if r.get("type") == "Image"]

print(f"Found {len(rows)} Image posts\n")

name_counts = Counter()
skipped = []
downloaded = []

for r in rows:
    caption = r.get("caption", "")
    alt = r.get("alt", "")
    shortcode = r.get("shortCode", "unknown")
    url = r.get("displayUrl", "")

    if not url:
        print(f"[SKIP] {shortcode} — no displayUrl")
        skipped.append(shortcode)
        continue

    cat_name = extract_cat_name(caption, alt)

    if not cat_name or cat_name in NOT_A_NAME or any(w in NOT_A_NAME for w in cat_name.split()):
        print(f"[SKIP no valid name] {shortcode} — guessed: {cat_name!r}")
        skipped.append(shortcode)
        continue

    safe_name = sanitize_filename(cat_name)
    name_counts[safe_name] += 1
    count = name_counts[safe_name]
    filename = f"{safe_name}.jpg" if count == 1 else f"{safe_name}_{count}.jpg"
    filepath = os.path.join(OUTPUT_DIR, filename)

    try:
        download_image(url, filepath)
        print(f"[OK] {filename} ← {shortcode}")
        downloaded.append(filename)
    except Exception as e:
        print(f"[ERROR] {shortcode} ({cat_name}) — {e}")
        skipped.append(shortcode)

print(f"\nDone: {len(downloaded)} downloaded, {len(skipped)} skipped")
print(f"Saved to: {OUTPUT_DIR}")
