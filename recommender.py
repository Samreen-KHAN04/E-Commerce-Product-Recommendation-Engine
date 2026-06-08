import pandas as pd
import heapq
from collections import defaultdict

from src.product import Product
from src.user import User


class RecommendationEngine:

    def __init__(self):

        self.products = {}
        self.users = {}

        self.category_products = defaultdict(set)

        self.product_categories = {}

    # ==================================================
    # LOAD PRODUCTS
    # ==================================================

    def load_products(
        self,
        properties_path,
        max_rows=500000
    ):

        print("\nLoading products...")

        try:

            df = pd.read_csv(
                properties_path,
                nrows=max_rows
            )

        except FileNotFoundError:

            print(
                "item_properties_part1.csv not found."
            )

            return

        # Keep only category rows

        df = df[
            df["property"] == "categoryid"
        ].copy()

        if df.empty:

            print(
                "No category mappings found."
            )

            return

        # Latest category wins

        df = df.sort_values(
            "timestamp"
        )

        latest_categories = {}

        for _, row in df.iterrows():

            item_id = int(
                row["itemid"]
            )

            category_id = str(
                row["value"]
            )

            latest_categories[
                item_id
            ] = category_id

        for item_id, category_id in (
            latest_categories.items()
        ):

            product = Product(
                item_id=item_id,
                category_id=category_id
            )

            self.products[
                item_id
            ] = product

            self.product_categories[
                item_id
            ] = category_id

            self.category_products[
                category_id
            ].add(item_id)

        print(
            f"Loaded {len(self.products)} products."
        )

    # ==================================================
    # LOAD USERS
    # ==================================================

    def load_users(
        self,
        events_path,
        max_rows=100000
    ):

        print("\nLoading users...")

        try:

            df = pd.read_csv(
                events_path,
                nrows=max_rows
            )

        except FileNotFoundError:

            print(
                "events.csv not found."
            )

            return

        for _, row in df.iterrows():

            visitor_id = int(
                row["visitorid"]
            )

            item_id = int(
                row["itemid"]
            )

            event = row["event"]

            if visitor_id not in self.users:

                self.users[
                    visitor_id
                ] = User(
                    visitor_id
                )

            self.users[
                visitor_id
            ].add_interaction(
                event,
                item_id
            )

        print(
            f"Loaded {len(self.users)} users."
        )

    # ==================================================
    # RECOMMENDATIONS
    # ==================================================

    def recommend(
        self,
        visitor_id,
        top_n=10
    ):

        if visitor_id not in self.users:

            return []

        user = self.users[
            visitor_id
        ]

        scores = defaultdict(int)

        interacted = set(

            user.views
            + user.cart
            + user.purchases

        )

        preferred_categories = set()

        for item in interacted:

            if item in self.product_categories:

                preferred_categories.add(
                    self.product_categories[
                        item
                    ]
                )

        # ------------------------------------------
        # CATEGORY SCORING
        # ------------------------------------------

        for category in preferred_categories:

            for candidate in self.category_products[
                category
            ]:

                if candidate not in interacted:

                    scores[
                        candidate
                    ] += 50

        # ------------------------------------------
        # CART BOOST
        # ------------------------------------------

        for item in user.cart:

            if item in self.product_categories:

                category = self.product_categories[
                    item
                ]

                for candidate in self.category_products[
                    category
                ]:

                    if candidate not in interacted:

                        scores[
                            candidate
                        ] += 30

        # ------------------------------------------
        # PURCHASE BOOST
        # ------------------------------------------

        for item in user.purchases:

            if item in self.product_categories:

                category = self.product_categories[
                    item
                ]

                for candidate in self.category_products[
                    category
                ]:

                    if candidate not in interacted:

                        scores[
                            candidate
                        ] += 70

        # ------------------------------------------
        # VIEW BOOST
        # ------------------------------------------

        for item in user.views:

            if item in self.product_categories:

                category = self.product_categories[
                    item
                ]

                for candidate in self.category_products[
                    category
                ]:

                    if candidate not in interacted:

                        scores[
                            candidate
                        ] += 10

        # ------------------------------------------
        # POPULARITY FALLBACK
        # ------------------------------------------

        if len(scores) == 0:

            popular_items = defaultdict(int)

            for other_user in (
                self.users.values()
            ):

                for item in (

                    other_user.views
                    + other_user.cart
                    + other_user.purchases

                ):

                    if item not in interacted:

                        popular_items[
                            item
                        ] += 1

            return heapq.nlargest(
                top_n,
                popular_items.items(),
                key=lambda x: x[1]
            )

        return heapq.nlargest(
            top_n,
            scores.items(),
            key=lambda x: x[1]
        )

    # ==================================================
    # SIMILAR PRODUCTS
    # ==================================================

    def similar_products(
        self,
        item_id,
        top_n=5
    ):

        if item_id not in self.product_categories:

            return []

        category = self.product_categories[
            item_id
        ]

        similar = [

            item

            for item in self.category_products[
                category
            ]

            if item != item_id

        ]

        return similar[:top_n]

    # ==================================================
    # TOP CATEGORIES
    # ==================================================

    def top_categories(
        self,
        top_n=10
    ):

        categories = []

        for category, items in (
            self.category_products.items()
        ):

            categories.append(
                (
                    category,
                    len(items)
                )
            )

        categories.sort(
            key=lambda x: x[1],
            reverse=True
        )

        return categories[:top_n]

    # ==================================================
    # ACTIVE USERS
    # ==================================================

    def active_users(
        self,
        top_n=10
    ):

        activity = []

        for user_id, user in (
            self.users.items()
        ):

            total = (

                len(user.views)
                + len(user.cart)
                + len(user.purchases)

            )

            activity.append(
                (
                    user_id,
                    total
                )
            )

        activity.sort(
            key=lambda x: x[1],
            reverse=True
        )

        return activity[:top_n]

    # ==================================================
    # RECALL@K
    # ==================================================

    def recall_at_k(
        self,
        visitor_id,
        k=10
    ):

        if visitor_id not in self.users:

            return 0

        user = self.users[
            visitor_id
        ]

        actual = set(
            user.purchases
        )

        if len(actual) == 0:

            return 0

        predicted = set(

            item

            for item, _ in

            self.recommend(
                visitor_id,
                k
            )
        )


        relevant = len(
            actual.intersection(
                predicted
            )
        )

        return round(
            relevant / len(actual),
            4
        )

    # ==================================================
    # SUMMARY
    # ==================================================

    def summary(self):

        print(
            "\n========== DATA SUMMARY =========="
        )

        print(
            f"Products Loaded : {len(self.products)}"
        )

        print(
            f"Users Loaded    : {len(self.users)}"
        )

        print(
            f"Categories      : {len(self.category_products)}"
        )

        print(
            "=================================="
        )