# -*- coding: utf-8 -*-
"""
实验3 案例1 —— 豆瓣图书（新书速递）爬取
教材 5.3 节 / 实验报告 案例1：爬取豆瓣读书新书速递数据，存入数据库
本脚本负责采集数据并保存为 CSV，供 database_demo.py 入库使用
"""
import csv
import requests
from parsel import Selector

URL = "http://www.bspider.top/doubanbook/"


def fetch(url):
    """请求页面并返回 Selector 对象"""
    r = requests.get(url, timeout=15)
    r.encoding = r.apparent_encoding
    r.raise_for_status()
    return Selector(r.text)


def parse(sel):
    """解析新书速递页面，提取每本书的信息"""
    books = []
    for frame in sel.xpath('//div[@class="detail-frame"]'):
        name = frame.xpath('.//h2/a/text()').get(default="").strip()
        link = frame.xpath('.//h2/a/@href').get(default="").strip()
        rating = " ".join(frame.xpath(
            './/p[contains(@class,"rating")]//span[contains(@class,"font-small")]/text()'
        ).getall()).strip()
        info = " ".join(frame.xpath(
            './/p[contains(@class,"color-gray")]/text()'
        ).getall()).strip()
        intro = " ".join(frame.xpath(
            './/p[@class="detail"]/text()'
        ).getall()).strip()
        if name:
            books.append({
                "name": name, "rating": rating,
                "info": info, "intro": intro, "link": link,
            })
    return books


def save_csv(books, path="data/douban_books.csv"):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["name", "rating", "info", "intro", "link"])
        w.writeheader()
        w.writerows(books)


if __name__ == "__main__":
    sel = fetch(URL)
    books = parse(sel)
    save_csv(books)
    print(f"共采集 {len(books)} 本图书，已保存到 data/douban_books.csv")
    for b in books[:5]:
        print(f"  {b['name']} | {b['rating']} | {b['info'][:40]}")
