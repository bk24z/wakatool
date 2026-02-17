import json
import pprint


def main() -> None:
    projects = ["p1", "p2"]
    with open(
        "path/to/wakatime-export.json"
    ) as f:
        data: dict = json.load(f)
    # pprint.pprint(data["days"][-2]["projects"][0])
    # pprint.pprint(data["days"][-2].keys())
    # pprint.pprint(data["days"][-2]["projects"])
    project_days = [
        p
        for p in [
            next(
                (
                    project_day
                    for project_day in day["projects"]
                    if project_day["name"] in projects
                ),
                # {"grand_total": {"total_seconds": 0}},
                None,
            )
            for day in data["days"]
        ]
        if p is not None
    ]
    # pprint.pprint(project_days[-2]["grand_total"]["total_seconds"])
    # pprint.pprint(project_days[0])
    # project_total_seconds = sum([day["projects"][project]["grand_total"]["total_seconds"] for day in data["days"]])
    project_total_seconds = sum(
        [project_day["grand_total"]["total_seconds"] for project_day in project_days]
    )
    project_total_hours = project_total_seconds / (60**2)
    print(project_total_seconds, project_total_hours)
    print(
        f"Project: {projects[0]}\nTotal hours spent on this project: {project_total_hours:.1f}"
    )


if __name__ == "__main__":
    main()
