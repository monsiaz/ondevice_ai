"""JSON-LD of a page: one @graph, built from what the page shows."""
import json

OG_KIND = {"home": "home", "model": "models", "family": "models", "device": "devices", "feature": "features",
           "guide": "guides", "compare": "compare"}


def breadcrumbs(site, page):
    lang = page["lang"]
    trail = [site.pages[lang][page_id] for page_id in ["home"] + page["crumbs"]] + [page]
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": position, "name": step["label"], "item": site.absolute(step["path"])}
            for position, step in enumerate(trail, start=1)
        ],
    }


def application(site, page):
    release, config = site.catalog.release, site.config
    app = {
        "@type": "SoftwareApplication", "name": config["siteName"], "description": page["description"],
        "operatingSystem": f"iOS {release['minimumOsVersion']}, iPadOS {release['minimumOsVersion']}",
        "applicationCategory": "UtilitiesApplication", "softwareVersion": release["liveVersion"],
        "downloadUrl": config["appStoreUrl"], "inLanguage": page["lang"],
        "offers": {"@type": "Offer", "price": f"{release['price']:g}", "priceCurrency": release["currency"]},
        "author": {"@type": "Person", "name": config["author"]},
    }
    if release["ratingCount"] > 0:
        app["aggregateRating"] = {"@type": "AggregateRating", "ratingValue": release["averageRating"],
                                  "ratingCount": release["ratingCount"]}
    return app


def graph(site, page):
    lang = page["lang"]
    url = site.absolute(page["path"])
    nodes = []
    if page["kind"] == "home":
        nodes.append(application(site, page))
        nodes.append({"@type": "WebSite", "name": site.config["siteName"], "url": url, "inLanguage": lang})
    else:
        nodes.append(breadcrumbs(site, page))
    if page.get("items"):
        nodes.append({
            "@type": "ItemList",
            "itemListElement": [
                {"@type": "ListItem", "position": position, "name": site.pages[lang][item]["label"],
                 "url": site.absolute(site.pages[lang][item]["path"])}
                for position, item in enumerate(page["items"], start=1)
            ],
        })
    if page["kind"] == "guide":
        nodes.append({
            "@type": "Article", "headline": page["h1"], "description": page["description"],
            "datePublished": page["updated"], "dateModified": page["updated"], "inLanguage": lang,
            "author": {"@type": "Person", "name": site.config["author"]}, "mainEntityOfPage": url,
            "image": site.absolute(f"/assets/og-guides-{lang}.png"),
        })
    if page.get("questions"):
        nodes.append({
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": question, "acceptedAnswer": {"@type": "Answer", "text": answer}}
                for question, answer in page["questions"]
            ],
        })
    return json.dumps({"@context": "https://schema.org", "@graph": nodes}, ensure_ascii=False)


def og_image(page):
    return f"og-{OG_KIND.get(page['kind'], page.get('section') or 'reference')}-{page['lang']}.png"
