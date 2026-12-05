# -*- coding: utf-8 -*-
"""第 1 讲作业 ②：安装 Python（Anaconda）并输出 Hello World。"""
import sys
from datetime import datetime

print("Hello World. Hello 龚博轩")
print(f"今天的日期是 {datetime.now():%Y-%m-%d}，我用的解释器版本是 Python {sys.version.split()[0]}。")
