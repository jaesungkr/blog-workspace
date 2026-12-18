"""Reproduce view-count scenarios and compare them with Korean audience sizes."""

import csv
from decimal import Decimal
from pathlib import Path

SOURCES = Path(__file__).parent / "sources"
POPULATION_SOURCE = SOURCES / "mois-2026-11-national.csv"
WEEKLY_USE_SOURCE = SOURCES / "kpf-2025-shortform-weekly.csv"
VIEW_COUNTS = (500_000, 2_000_000)
PLAYS_PER_PERSON = (1, 2)
AGE_GROUPS = ("10~19세", "20~29세", "30~39세")
TARGET_AGE_GROUPS = ("19~29세", "30~39세")
TABLE_VIEWS = (500_000, 1_000_000, 2_000_000, 5_000_000, 10_000_000)
PLATFORMS = (("Shorts", "shorts_pct"), ("Reels", "reels_pct"))


def main():
    with POPULATION_SOURCE.open(encoding="utf-8", newline="") as source:
        population = {row["group"]: int(row["people"]) for row in csv.DictReader(source)}
    population["10~39세"] = sum(population[group] for group in AGE_GROUPS)

    print("views,average_plays_per_person,viewers_as_scenario")
    for views in VIEW_COUNTS:
        for plays in PLAYS_PER_PERSON:
            print(f"{views},{plays},{views // plays}")

    print("\ngroup,registered_population,500000_as_pct,2000000_as_pct,250000_as_pct,1000000_as_pct")
    for group in ("전체", *AGE_GROUPS, "10~39세"):
        people = population[group]
        one_play = [f"{views / people:.4%}" for views in VIEW_COUNTS]
        two_plays = [f"{views / 2 / people:.4%}" for views in VIEW_COUNTS]
        print(",".join([group, str(people), *one_play, *two_plays]))

    with WEEKLY_USE_SOURCE.open(encoding="utf-8", newline="") as source:
        survey_rows = {row["age_group"]: row for row in csv.DictReader(source)}
    frame_counts = {
        group: int(row["population_male"]) + int(row["population_female"])
        for group, row in survey_rows.items()
    }
    weekly_users = {
        platform: {
            group: frame_counts[group] * Decimal(row[column]) / 100
            for group, row in survey_rows.items()
        }
        for platform, column in PLATFORMS
    }

    # Two plays per viewer, with half the viewers in the target age group.
    target_viewers = [views // 2 // 2 for views in VIEW_COUNTS]
    print("\nage_group,platform,frame_population,weekly_use_pct,weekly_users_estimate,125000_as_pct,500000_as_pct")
    for group in TARGET_AGE_GROUPS:
        for platform, column in PLATFORMS:
            users = weekly_users[platform][group]
            audience_shares = [f"{count / users:.4%}" for count in target_viewers]
            print(",".join([
                group, platform, str(frame_counts[group]),
                survey_rows[group][column], f"{users:.3f}", *audience_shares,
            ]))

    print("\nage_group,platform,adult_weekly_users_estimate,share_of_adult_users,age_viewers_at_500000,age_viewers_at_2000000")
    for platform, _ in PLATFORMS:
        adult_users = sum(weekly_users[platform].values())
        for group in TARGET_AGE_GROUPS:
            age_share = weekly_users[platform][group] / adult_users
            audience = [f"{(views // 2) * age_share:.2f}" for views in VIEW_COUNTS]
            print(",".join([
                group, platform, f"{adult_users:.3f}", f"{age_share:.4%}", *audience,
            ]))

    # 20·30대 지인 10명·100명 중 시청자 수: 한 사람이 한 번씩, 국내 한국인만 봤다고 가정
    twenties_thirties = population["20~29세"] + population["30~39세"]
    print("\nviews,audience_share_assumption,share_pct,per_10_people,per_100_people")
    scenarios = [("half", Decimal("0.5")), ("all", Decimal(1)), ("half_two_plays", Decimal("0.25"))]
    for platform, _ in PLATFORMS:
        users = weekly_users[platform]
        young_share = sum(users[group] for group in TARGET_AGE_GROUPS) / sum(users.values())
        scenarios.append((f"{platform}_19_39", young_share))
    for name, share in scenarios:
        for views in TABLE_VIEWS:
            ratio = views * share / twenties_thirties
            print(f"{views},{name},{share:.4%},{ratio * 10:.3f},{ratio * 100:.2f}")

    # 시청자 절반이 20·30대일 때, 서로 독립인 지인 10명 중 한 명 이상이 봤을 확률
    print("\nviews,probability_at_least_one_of_10")
    for views in TABLE_VIEWS:
        ratio = views * Decimal("0.5") / twenties_thirties
        print(f"{views},{1 - (1 - ratio) ** 10:.2%}")

    # 주변 10명 중 정해진 인원이 보는 데 필요한 조회수
    print("\nviewers_per_10,views_needed")
    for viewers in (1, 5):
        print(f"{viewers},{viewers * twenties_thirties / 10 / 0.5:.0f}")

    # 200만 회를 성인 200만 명이 한 번씩 보고, 나이 구성이 앱 주간 이용자와 같을 때
    print("\nage_group,platform,per_100_people_at_2000000")
    for platform, _ in PLATFORMS:
        adult_users = sum(weekly_users[platform].values())
        for group, users in weekly_users[platform].items():
            per_100 = 2_000_000 * users / adult_users / frame_counts[group] * 100
            print(f"{group},{platform},{per_100:.2f}")


if __name__ == "__main__":
    main()
