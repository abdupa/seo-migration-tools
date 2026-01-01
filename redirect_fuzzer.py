import csv
import difflib
from typing import List, Tuple

class RedirectFuzzer:
    """
    Automates the mapping of legacy URLs to a new site structure 
    using string similarity (Fuzzy Matching).
    """
    
    def __init__(self, legacy_urls: List[str], new_sitemap: List[str]):
        self.legacy_urls = legacy_urls
        self.new_sitemap = new_sitemap

    def find_best_match(self, legacy_url: str, cutoff: float = 0.6) -> Tuple[str, float]:
        """Finds the most similar URL in the new sitemap."""
        # Extract the slug (last part of URL) for better matching
        legacy_slug = legacy_url.strip('/').split('/')[-1]
        
        matches = difflib.get_close_matches(legacy_url, self.new_sitemap, n=1, cutoff=cutoff)
        
        if matches:
            # Calculate confidence score
            score = difflib.SequenceMatcher(None, legacy_url, matches[0]).ratio()
            return matches[0], round(score, 2)
        
        return "MANUAL_REVIEW_REQUIRED", 0.0

    def generate_map(self, output_file: str):
        """Generates a CSV redirect map."""
        with open(output_file, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Legacy URL", "Target URL", "Confidence Score"])
            
            for url in self.legacy_urls:
                target, score = self.find_best_match(url)
                writer.writerow([url, target, score])
        
        print(f"✅ Redirect map generated: {output_file}")

# --- MOCK DATA FOR PORTFOLIO DEMONSTRATION ---
if __name__ == "__main__":
    # Simulate the 2,000 legacy pages
    old_pages = [
        "https://site.com/old-service-ohio/",
        "https://site.com/services/cleaning-v1/",
        "https://site.com/about-us-legacy-v2/"
    ]
    
    # Simulate the new 400-page silo structure
    new_structure = [
        "https://site.com/location/miami/cleaning-services/",
        "https://site.com/about/",
        "https://site.com/contact/"
    ]

    fuzzer = RedirectFuzzer(old_pages, new_structure)
    fuzzer.generate_map("redirect_map_v1.csv")