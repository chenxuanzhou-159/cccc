import unittest
from Tools import log
from BeautifulReport import BeautifulReport
if __name__ == '__main__':
    log()
    suite=unittest.defaultTestLoader.discover(start_dir="./",pattern="A3mall.py")
    runner=BeautifulReport(suite)
    runner.report(description="这是A3mall报告",filename="baogao.html",report_dir="./")
