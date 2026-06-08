class ReportGenerator:

    @staticmethod
    def generate_report(engine,
                        visitor_id,
                        filename="outputs/recommendation_report.txt"):

        recommendations = engine.recommend(
            visitor_id,
            top_n=10
        )

        similar = []

        user = engine.users.get(visitor_id)

        if user and user.purchases:

            last_item = user.purchases[-1]

            similar = engine.similar_products(
                last_item,
                top_n=5
            )

        recall = engine.recall_at_k(
            visitor_id,
            k=10
        )

        with open(filename, "w") as file:

            file.write(
                "=====================================\n"
            )

            file.write(
                " E-COMMERCE RECOMMENDATION REPORT\n"
            )

            file.write(
                "=====================================\n\n"
            )

            file.write(
                f"Visitor ID: {visitor_id}\n\n"
            )

            file.write(
                "TOP 10 RECOMMENDATIONS\n"
            )

            file.write(
                "----------------------\n"
            )

            if recommendations:

                for item, score in recommendations:

                    file.write(
                        f"Item ID: {item}"
                        f" | Score: {score}\n"
                    )

            else:

                file.write(
                    "No recommendations found.\n"
                )

            file.write("\n")

            file.write(
                "SIMILAR PRODUCTS\n"
            )

            file.write(
                "----------------\n"
            )

            if similar:

                for item in similar:

                    file.write(
                        f"Item ID: {item}\n"
                    )

            else:

                file.write(
                    "No similar products found.\n"
                )

            file.write("\n")

            file.write(
                f"Recall@10: {recall}\n"
            )

        print(
            f"\nReport saved to: {filename}"
        )