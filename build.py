"""products.csv -> index.html (뽀요픽 제품 번호 리스트)

규칙: 번호(no)는 한 번 정하면 절대 바꾸거나 재사용하지 않는다. 영상에서 "[12]번"으로 안내하기 때문.
새 제품은 맨 아래에 다음 번호로 추가. 판매 중단 등으로 빼려면 행을 지우지 말고 url을 비운다.

사용: python build.py
"""
import csv
import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECKLIST_URL = "https://docs.google.com/spreadsheets/d/1KQMOO40P7hctUcsKRcR-73ZiL99oaSPeo1MKUltxl2A/copy"
DISCLOSURE = "이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다."


def main():
    rows = list(csv.DictReader(open(HERE / "products.csv", encoding="utf-8")))
    nos = [int(r["no"]) for r in rows]
    assert len(nos) == len(set(nos)), "번호 중복"
    items = [{"no": int(r["no"]), "name": r["name"], "group": r["group"], "used": r["used"],
              "tip": r["tip"], "url": r["url"]} for r in rows if r["url"].strip()]
    groups = list(dict.fromkeys(i["group"] for i in items))
    page = (HERE / "template.html").read_text(encoding="utf-8")
    page = (page.replace("{{DATA}}", json.dumps(items, ensure_ascii=False))
                .replace("{{GROUPS}}", json.dumps(groups, ensure_ascii=False))
                .replace("{{DISCLOSURE}}", html.escape(DISCLOSURE))
                .replace("{{CHECKLIST_URL}}", CHECKLIST_URL)
                .replace("{{COUNT}}", str(len(items))))
    (HERE / "index.html").write_text(page, encoding="utf-8")
    print(f"index.html: 제품 {len(items)}개, 그룹 {len(groups)}개")


if __name__ == "__main__":
    main()
