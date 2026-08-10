from datetime import date, timedelta


class BinService:

    # Known "all four bins" collection date
    ANCHOR_DATE = date(2026, 8, 12)

    WEEK_A_BINS = [
        "Glass",
        "Food",
        "Recycling",
        "General",
    ]

    WEEK_B_BINS = [
        "Food",
        "Recycling",
    ]

    def get_next_collections(self, count: int = 2) -> list[dict]:

        today = date.today()

        # Find the first Wednesday on or after today
        days_until_wednesday = (2 - today.weekday()) % 7
        next_collection = today + timedelta(
            days=days_until_wednesday
        )

        collections = []

        for i in range(count):

            collection_date = (
                next_collection
                + timedelta(weeks=i)
            )

            weeks_from_anchor = (
                (collection_date - self.ANCHOR_DATE).days
                // 7
            )

            if weeks_from_anchor % 2 == 0:
                bins = self.WEEK_A_BINS
            else:
                bins = self.WEEK_B_BINS

            collections.append({
                "date": collection_date,
                "day": collection_date.strftime("%A"),
                "bins": bins,
            })

        return collections