# SEO Migration & Data Integrity Tools 🛠️

A collection of Python utilities designed to automate large-scale website restructuring and SEO migrations.

## 🚀 Redirect Fuzzer (`redirect_fuzzer.py`)
This script solves the "Legacy Bloat" problem. When pruning a site from 2,000+ pages down to 400, manual redirect mapping is prone to human error and redirect loops.

**Features:**
- **Fuzzy Logic Matching:** Uses `difflib` to automatically suggest the most relevant target URL for pruned legacy content.
- **Confidence Scoring:** Assigns a match score (0.0 - 1.0) so engineers can focus only on "Low Confidence" URLs that require manual review.
- **Bulk Processing:** Designed to handle thousands of URLs from Screaming Frog exports in seconds.

## 🛠️ Usage
1. Prepare a list of legacy URLs (e.g., from Ahrefs or GSC).
2. Prepare the new Silo Sitemap.
3. Run the script to generate a Rank Math-ready CSV import.

```bash
python redirect_fuzzer.py