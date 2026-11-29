"""Indeed API 示例（Indeed API in Python）。

  python main.py jobs "python developer" --out jobs.csv       # 搜职位 / search jobs
  python main.py company https://www.indeed.com/cmp/Microsoft # 公司资料 / company profile
  python main.py reviews Microsoft --out reviews.csv          # 公司评价 / company reviews
  python main.py salaries Microsoft --out salaries.csv        # 公司薪资 / salaries
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    j = sub.add_parser("jobs", help="按关键词搜职位 / search jobs")
    j.add_argument("keyword")
    j.add_argument("--location", help="城市或地区，如 San Francisco, CA / city or region")
    c = sub.add_parser("company", help="公司资料 / company profile")
    c.add_argument("url")
    r = sub.add_parser("reviews", help="公司的员工评价 / company reviews")
    r.add_argument("company")
    s = sub.add_parser("salaries", help="公司薪资 / company salaries")
    s.add_argument("company")
    for x in (j, c, r, s):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "jobs":
        params = {"keyword": a.keyword, **({"location": a.location} if a.location else {})}
        rows, charged = fetch("search", params)
    elif a.cmd == "company":
        rows, charged = fetch("profile", {"url": a.url})
    elif a.cmd == "reviews":
        rows, charged = fetch("company_reviews", {"company": a.company})
    else:
        rows, charged = fetch("salaries", {"company": a.company})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
