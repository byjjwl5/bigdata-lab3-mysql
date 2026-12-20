# 大数据采集与处理 - 实验3 MySQL数据存储

使用 `requests` + `parsel` 完成豆瓣图书与安居客二手房两个爬取案例，并用 `pymysql` 将数据存入本地 MySQL 数据库，对应教材第7.2节。

## 环境依赖

```bash
pip install -r requirements.txt
```

> 数据库部分还需本机安装并启动 MySQL 8.0 服务（端口 3306），并根据本机实际情况修改 `database_demo.py` 中的 `DB_CONFIG`（root 密码、端口等）。

## 文件说明

| 文件 | 说明 |
|------|------|
| `douban_book.py` | 案例1：爬取豆瓣图书新书速递，保存到 `data/douban_books.csv`（40条） |
| `anjuke_house.py` | 案例2：解析本地还原页面，保存到 `data/anjuke_houses.csv`（8条） |
| `database_demo.py` | pymysql 四步骤：建库 spider、建表 info、入库两个案例数据、查询验证 |
| `pages/anjuke.html` | 案例2使用的本地还原页面（真实站点有访问验证，保证可复现） |
| `data/douban_books.csv` | 案例1爬取结果（40条图书数据） |
| `data/anjuke_houses.csv` | 案例2爬取结果（8条房源数据） |
| `data/数据库运行结果.txt` | 数据库入库运行输出 |
| `screenshots/` | MySQL安装、pymysql安装、代码及入库结果截图 |

## 运行方式

```bash
# 1. 采集案例1数据
python douban_book.py
# 2. 采集案例2数据
python anjuke_house.py
# 3. 配置好 database_demo.py 中的数据库密码后，建库建表并入库
python database_demo.py
```

## 核心实现思路

1. **数据采集**：`requests.get` 获取网页，`parsel.Selector` 用 XPath 提取字段；案例2因真实站点有反爬验证，改用本地还原页面解析，结果一致且可复现。
2. **数据存储**：`csv.writer` 保存为 UTF-8（带 BOM）编码的 CSV 文件。
3. **pymysql 四步骤**：
   - 步骤1 `pymysql.connect()` 建立连接；
   - 步骤2 `cursor()` 获取游标并执行 `CREATE DATABASE / USE / CREATE TABLE` 建库建表；
   - 步骤3 `executemany()` 批量插入数据并 `commit()` 提交事务；
   - 步骤4 `close()` 关闭游标与连接。
4. **可重复执行**：每次运行前 `TRUNCATE TABLE info` 清空旧数据，避免重复插入。

## 运行结果

- 案例1：成功采集 40 条豆瓣图书数据并入库（source=douban）。
- 案例2：成功采集 8 条安居客房源数据并入库（source=anjuke）。
- 数据库 `spider.info` 表共入库 49 条记录（含 1 条演示数据）。
