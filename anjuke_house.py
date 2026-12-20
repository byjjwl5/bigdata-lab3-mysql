# -*- coding: utf-8 -*-
"""
实验3 案例2 —— 安居客二手房信息爬取
教材 5.4 节 / 实验报告 案例2：爬取二手房信息，存入数据库
本地还原页面（因真实站点有访问验证），解析本地 HTML 文件
"""
import csv
import os
from parsel import Selector

# 本地还原页面路径（真实站点有反爬验证，使用本地页面保证可复现）
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(BASE_DIR, "pages", "anjuke.html")


def parse(path=PAGE):
    """解析安居客二手房列表页面"""
    sel = Selector(open(path, encoding="utf-8").read())
    houses = []
    for item in sel.xpath('//div[@class="list-item"]'):
        title = item.xpath('.//a[@class="title"]/text()').get(default="").strip()
        price = item.xpath('.//span[@class="price"]/text()').get(default="").strip()
        desc = " ".join(item.xpath('.//div[@class="desc"]/text()').getall()).strip()
        comm = item.xpath('.//div[@class="comm"]/text()').get(default="").strip()
        # 拆分描述：户型 | 面积 | 朝向 | 楼层
        parts = [p.strip() for p in desc.split("|")]
        huxing = parts[0] if len(parts) > 0 else ""
        area = parts[1] if len(parts) > 1 else ""
        chaoxiang = parts[2] if len(parts) > 2 else ""
        floor = parts[3] if len(parts) > 3 else ""
        if title:
            houses.append({
                "title": title, "price": price, "huxing": huxing,
                "area": area, "chaoxiang": chaoxiang, "floor": floor,
                "community": comm,
            })
    return houses


def save_csv(houses, path="data/anjuke_houses.csv"):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=[
            "title", "price", "huxing", "area", "chaoxiang", "floor", "community"])
        w.writeheader()
        w.writerows(houses)


if __name__ == "__main__":
    houses = parse()
    save_csv(houses)
    print(f"共采集 {len(houses)} 条房源，已保存到 data/anjuke_houses.csv")
    for h in houses[:5]:
        print(f"  {h['title']} | {h['price']} | {h['huxing']} | {h['area']}")
