# # from signals.external_signal_processor import preprocess_external_data
# # def evidence_aggregator_node(state):

# #     tool_results = state["tool_results"]

# #     evidence = preprocess_external_data(tool_results)

# #     scraper_data = tool_results.get("company_site", {})

# #     website_text = scraper_data.get("text_content", [])

# #     if website_text:

# #         evidence["Technology"] = {
# #             "website_samples": website_text[:5]
# #         }

# #         evidence["Expansion"] = {
# #             "pages": scraper_data.get("pages_scraped", 0),
# #             "sample_pages": [p["url"] for p in scraper_data.get("pages", [])[:5]]
# #         }

# #     return {
# #         "company": state["company"],
# #         "company_url": state.get("company_url"),
# #         "evidence": evidence
# #     }

# # def evidence_aggregator_node(state):

# #     tool_results = state["tool_results"]

# #     # preprocess all tool outputs
# #     evidence = preprocess_external_data(tool_results)

# #     # add company website evidence if available
# #     scraper_data = tool_results.get("company_site", {})

# #     if scraper_data:

# #         pages_scraped = scraper_data.get("pages_scraped", 0)
# #         pages = scraper_data.get("pages", [])
# #         texts = scraper_data.get("text_content", [])

# #         evidence["CompanyWebsite"] = {
# #             "pages_scraped": pages_scraped,
# #             "sample_pages": [p["url"] for p in pages[:5]],
# #             "content_blocks": len(texts)
# #         }

# #     return {
# #         "company": state["company"],
# #         "company_url": state.get("company_url"),
# #         "evidence": evidence
# #     }

# from signals.external_signal_processor import preprocess_external_data


# def evidence_aggregator_node(state):

#     tool_results = state["tool_results"]

#     evidence = preprocess_external_data(tool_results)

#     scraper_data = tool_results.get("company_site", {})

#     website_text = scraper_data.get("text_content", [])

#     if website_text:

#         evidence["Technology"] = {
#             "website_samples": website_text[:2]
#         }

#         evidence["Expansion"] = {
#             "pages": scraper_data.get("pages_scraped", 0),
#             "sample_pages": [
#                 p["url"]
#                 for p in scraper_data.get("pages", [])[:3]
#             ]
#         }

#     return {
#         "company": state["company"],
#         "company_url": state.get("company_url"),
#         "evidence": evidence
#     }

from signals.external_signal_processor import preprocess_external_data


def evidence_aggregator_node(state):

    tool_results = state["tool_results"]

    evidence = preprocess_external_data(tool_results)

    scraper_data = tool_results.get("company_site", {})

    website_text = scraper_data.get("text_content", [])

    if website_text:

        # Only take small useful samples
        samples = website_text[:2]

        evidence["Technology"]["website_samples"] = samples

        evidence["Expansion"]["summary"] += (
            f" The company website contains {scraper_data.get('pages_scraped',0)} pages."
        )

        evidence["Expansion"]["sample_pages"] = [
            p["url"]
            for p in scraper_data.get("pages", [])[:3]
        ]

    return {
        "company": state["company"],
        "company_url": state.get("company_url"),
        "evidence": evidence
    }