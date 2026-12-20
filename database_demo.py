# -*- coding: utf-8 -*-
"""
实验3 —— MySQL 数据存储（pymysql）
教材 7.2 节：创建数据库 spider、表 info，用 Python 连接数据库并新增数据
本脚本演示 pymysql 连接 MySQL 的完整四步骤，并把案例1/案例2采集的数据入库
"""
import csv
import os
import pymysql

# ============ 数据库配置（按本机实际修改）============
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "613613",   # 本机 MySQL root 密码
    "port": 3306,
    "charset": "utf8mb4",
}

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def connect():
    """步骤1：建立数据库连接"""
    conn = pymysql.connect(**DB_CONFIG)
    return conn


def create_db_and_table(conn):
    """步骤2：创建数据库 spider 和数据表 info"""
    with conn.cursor() as cur:
        cur.execute("CREATE DATABASE IF NOT EXISTS spider DEFAULT CHARSET utf8mb4")
        cur.execute("USE spider")
        cur.execute("""
            CREATE TABLE IF NOT EXISTS info (
                id INT AUTO_INCREMENT PRIMARY KEY,
                source VARCHAR(50) COMMENT '数据来源',
                title VARCHAR(200) COMMENT '标题/名称',
                detail VARCHAR(500) COMMENT '详情/评分/价格',
                extra TEXT COMMENT '其他信息'
            ) DEFAULT CHARSET utf8mb4
        """)
        # 每次运行前清空表，保证脚本可重复执行且结果干净
        cur.execute("TRUNCATE TABLE info")
    conn.commit()
    print("数据库 spider 与表 info 已就绪（已清空旧数据）")


def insert_demo(conn):
    """教材7.2基础演示：向 info 表新增一条测试数据"""
    with conn.cursor() as cur:
        cur.execute("USE spider")
        cur.execute(
            "INSERT INTO info(source, title, detail, extra) VALUES(%s,%s,%s,%s)",
            ("demo", "测试图书", "Python连接MySQL", "pymysql 插入测试"),
        )
    conn.commit()
    print("已插入一条演示数据")


def insert_books(conn):
    """案例1：豆瓣图书数据入库"""
    path = os.path.join(BASE_DIR, "data", "douban_books.csv")
    rows = []
    with open(path, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            rows.append(("douban", r["name"],
                         f"评分:{r['rating']}", f"{r['info']} | {r['intro']}"))
    with conn.cursor() as cur:
        cur.execute("USE spider")
        cur.executemany(
            "INSERT INTO info(source,title,detail,extra) VALUES(%s,%s,%s,%s)", rows)
    conn.commit()
    print(f"案例1：已入库 {len(rows)} 条豆瓣图书数据")


def insert_houses(conn):
    """案例2：安居客二手房数据入库"""
    path = os.path.join(BASE_DIR, "data", "anjuke_houses.csv")
    rows = []
    with open(path, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            rows.append(("anjuke", r["title"],
                         f"总价:{r['price']}",
                         f"{r['huxing']} | {r['area']} | {r['community']}"))
    with conn.cursor() as cur:
        cur.execute("USE spider")
        cur.executemany(
            "INSERT INTO info(source,title,detail,extra) VALUES(%s,%s,%s,%s)", rows)
    conn.commit()
    print(f"案例2：已入库 {len(rows)} 条安居客房源数据")


def query_all(conn):
    """步骤3：查询验证   步骤4：关闭连接（在 main 中）"""
    with conn.cursor() as cur:
        cur.execute("USE spider")
        cur.execute("SELECT source, COUNT(*) FROM info GROUP BY source")
        print("各来源入库统计：")
        for src, cnt in cur.fetchall():
            print(f"  {src}: {cnt} 条")
        cur.execute("SELECT id,source,title,detail FROM info LIMIT 5")
        print("前5条记录：")
        for row in cur.fetchall():
            print("  ", row)


if __name__ == "__main__":
    # 步骤1：连接
    conn = connect()
    print("数据库连接成功")
    try:
        create_db_and_table(conn)   # 步骤2：建库建表
        insert_demo(conn)           # 基础演示：新增数据
        insert_books(conn)          # 案例1入库
        insert_houses(conn)         # 案例2入库
        query_all(conn)             # 步骤3：查询验证
    finally:
        conn.close()                # 步骤4：关闭连接
        print("数据库连接已关闭")
