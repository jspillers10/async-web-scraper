import csv

def write_csv_report(page_data, filename="report.csv"):
    fieldnames = ["page_url", "h1", "first_paragraph", "outgoing_link_urls", "image_urls"]
    with open(filename, 'w', newline="", encoding="utf-8") as o:
        writer = csv.DictWriter(o, fieldnames=fieldnames)
        writer.writeheader()
        for page in page_data.values():
            if page is None:
                continue

            row = {
                "page_url": page.get("url"),
                "h1": page.get("h1"),
                "first_paragraph": page.get("first_paragraph"),
                # Join the lists into strings here!
                "outgoing_link_urls": ";".join(page.get("outgoing_links", [])),
                "image_urls": ";".join(page.get("image_urls", []))
            }
            writer.writerow(row)