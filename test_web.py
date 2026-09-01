from web_verifier import verify_news


news = input("Enter a news claim: ")

result = verify_news(news)


print("\n==============================")
print("REAL-TIME NEWS VERIFICATION")
print("==============================")


print("\nStatus:")
print(result["status"])


print("\nSupporting sources:")
print(result["supporting"])


print("Related sources:")
print(result["related"])


print("Unclear sources:")
print(result["unclear"])


print("\nEvidence Score:")
print(result["evidence_score"], "%")


print("\nFINAL VERDICT:")
print(result["final_verdict"])


print("\nExplanation:")
print(result["verdict_message"])


print("\nSources:")


for source in result["sources"]:

    print("\n------------------------------")

    print("Title:", source["title"])

    print("Source:", source["source"])

    print("Date:", source["date"])

    print(
        "Similarity:",
        source["similarity"],
        "%"
    )

    print(
        "Evidence:",
        source["evidence"]
    )

    print(
        "Reliability:",
        source["reliability"]
    )

    print("Link:", source["link"])