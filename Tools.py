import logging
from BeautifulReport import BeautifulReport
def baogao(suite):
    BeautifulReport(suite).report(description="这是一个报告",filename="baogao.html",report_dir="./")
def log():
    re=logging.basicConfig(level=logging.DEBUG,format="%(levelname)s - %(filename)s - %(message)s",filename="rizhi.log",filemode="a")
    return re
