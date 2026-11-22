def word_counts(text):
    counts = {}
    for word in text.lower().split():
        word = word.strip(".,!?;:")
        if not word:
            continue
        counts[word] = counts.get(word, 0) + 1
    return counts


def sorted_word_pairs(text):
    counts = word_counts(text)
    return [(word, counts[word]) for word in sorted(counts)]



def common_topics(first, second):
    return sorted(set(first) & set(second))


def all_topics(first, second):
    return sorted(set(first) | set(second))



def make_record():
    record = {"title": "Python", "hours": 4}
    record["hours"] = 6
    record["completed"] = False
    pair = (record["title"], record["hours"])
    return pair


def totals_by_category(records):
    totals = {}
    for record in records:
        category = record["category"]
        totals[category] = totals.get(category, 0) + record["amount"]
    return totals


def titles_in_category(records, category):
    return [record["title"] for record in records
            if record["category"] == category]


def summary_sorted_by_total(records):
    totals = totals_by_category(records)
    return sorted(totals.items(), key=lambda item: (-item[1], item[0]))


if __name__ == "__main__":
    records = [
        {"title": "A", "category": "основное", "amount": 4},
        {"title": "B", "category": "дополнительное", "amount": 2},
        {"title": "C", "category": "основное", "amount": 3},
    ]

    print("Частоты:", word_counts("Python, python! SQL"))
    print("Пары:", sorted_word_pairs("Python, python! SQL"))

    print("Общие:", common_topics(["python", "sql", "python"],
                                  ["sql", "git"]))
    print("Все:", all_topics(["python", "sql", "python"],
                             ["sql", "git"]))

    print("Пара:", make_record())
    print("Сводка:", totals_by_category(records))

    for category in sorted(totals_by_category(records)):
        total = totals_by_category(records)[category]
        print(f"{category}: {total} ч")

    query = input("Категория: ").strip()
    print("Найдено:", titles_in_category(records, query))
    print("По убыванию суммы:", summary_sorted_by_total(records))