from src.recommender import RecommendationEngine
from src.report_generator import ReportGenerator


def menu():

    print("\n" + "=" * 50)

    print(
        " E-COMMERCE RECOMMENDATION ENGINE "
    )

    print("=" * 50)

    print("1. View Dataset Summary")
    print("2. Show Active Users")
    print("3. Generate Recommendations")
    print("4. Similar Products")
    print("5. Top Categories")
    print("6. Recall@10")
    print("7. Export Report")
    print("8. Exit")

    print("=" * 50)


def main():

    engine = RecommendationEngine()

    print(
        "\nLoading datasets..."
    )

    engine.load_products(
        "data/item_properties_part1.csv",
        max_rows=500000
    )

    engine.load_users(
        "data/events.csv",
        max_rows=100000
    )

    print(
        "\nDatasets loaded successfully!"
    )

    while True:

        menu()

        choice = input(
            "\nEnter choice: "
        )

        # =========================

        if choice == "1":

            engine.summary()

        # =========================

        elif choice == "2":

            print(
                "\nMost Active Users"
            )

            print("-" * 40)

            for uid, count in (
                engine.active_users()
            ):

                print(
                    f"Visitor ID: {uid}"
                    f" | Interactions: {count}"
                )

        # =========================

        elif choice == "3":

            visitor_id = int(
                input(
                    "Visitor ID: "
                )
            )

            top_n = int(
                input(
                    "Top N: "
                )
            )

            recommendations = (
                engine.recommend(
                    visitor_id,
                    top_n
                )
            )

            print(
                "\nRecommendations"
            )

            print("-" * 40)

            if recommendations:

                for item, score in (
                    recommendations
                ):

                    print(
                        f"Item: {item}"
                        f" | Score: {score}"
                    )

            else:

                print(
                    "No recommendations found."
                )

        # =========================

        elif choice == "4":

            item_id = int(
                input(
                    "Item ID: "
                )
            )

            products = (
                engine.similar_products(
                    item_id
                )
            )

            print(
                "\nSimilar Products"
            )

            print("-" * 40)

            for item in products:

                print(
                    f"Item ID: {item}"
                )

        # =========================

        elif choice == "5":

            print(
                "\nTop Categories"
            )

            print("-" * 40)

            for cat, count in (
                engine.top_categories()
            ):

                print(
                    f"Category: {cat}"
                    f" | Products: {count}"
                )

        # =========================

        elif choice == "6":

            visitor_id = int(
                input(
                    "Visitor ID: "
                )
            )

            print(
                f"\nRecall@10 = "
                f"{engine.recall_at_k(visitor_id)}"
            )

        # =========================

        elif choice == "7":

            visitor_id = int(
                input(
                    "Visitor ID: "
                )
            )

            ReportGenerator.generate_report(
                engine,
                visitor_id
            )

        # =========================

        elif choice == "8":

            print(
                "\nExiting..."
            )

            break

        else:

            print(
                "Invalid choice."
            )


if __name__ == "__main__":
    main()