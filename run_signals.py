from app.workflow.signal_graph import build_signal_graph


def main():

    company = input("Enter company name: ")
    company_url = input("Enter company website: ")

    graph = build_signal_graph()

    result = graph.invoke({
        "company": company,
        "company_url": company_url
    })

    print("\n==============================")
    print("FINAL SIGNALS")
    print("==============================")

    for k, v in result["signals"].items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()