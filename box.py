"""这是一个中文工具箱
function calculateTotal(items) {
  return items.reduce((total, item) => {
    return total + item.price * item.quantity;
  }, 0);
}
```

"""
import pretty_errors
import jupyter
import sympy as sp
import math
import time 
import random
import random2
from tqdm import *
from colorama import *
from cfonts import *
from datetime import datetime
import requests
import json
import sys
from collections import *
import os
from translate import *
from mpmath import *
import cmath
import re
import logging
from functools import wraps
from inputimeout import inputimeout, TimeoutOccurred
from faker import Faker
import pyperclip
import schedule
from diagrams import *
from rich.console import Console
from rich.syntax import Syntax
from bs4 import BeautifulSoup
#from redarsenal import x_打字机,打字机,search_rainbow,fast_develop_print,fast_develop_input,develop_input,develop_print,zlytrigonometric_functions,zlyfactorial
def search_rainbow(索引):    
    颜色列表 = [
        '\033[91m',  # 红色
        '\033[93m',  # 黄色
        '\033[92m',  # 绿色
        '\033[94m',  # 蓝色
        '\033[95m',  # 紫色
        '\033[96m'   # 青色
        '\033[97m'   # 白色
    ]
    return 颜色列表[索引 % len(颜色列表)]
def 打字机(文本, 延迟=0.01):
    for 索引, 字符 in enumerate(文本):
        颜色 = search_rainbow(索引)
        print(f"{颜色}{字符}", end='', flush=True)
        time.sleep(延迟)
    # 重置颜色
    print('\033[0m')
    
def x_打字机(文本, 延迟=0.00000000000001):
    for 索引, 字符 in enumerate(文本):
        颜色 = search_rainbow(索引)
        print(f"{颜色}{字符}", end='', flush=True)
        time.sleep(延迟)
    print('\033[0m')
    
def develop_print(文本, 延迟=0.01):
    for 索引, 字符 in enumerate(文本):
        颜色 = search_rainbow(索引)
        print(f"{颜色}{字符}", end='', flush=True)
        time.sleep(延迟)
    # 重置颜色
    print('\033[0m')
    
def fast_develop_print(文本, 延迟=0.00000000000001):
    for 索引, 字符 in enumerate(文本):
        颜色 = search_rainbow(索引)
        print(f"{颜色}{字符}", end='', flush=True)
        time.sleep(延迟)
    print('\033[0m')

def develop_input(text):
    develop_print(text)
    输入=input()
    return 输入
    
def fast_develop_input(text):
    fast_develop_print(text)
    输入=input()
    return 输入				
def 配置日志器():
    日志器 = logging.getLogger("易懂日志")
    日志器.setLevel(logging.INFO)
    日志器.propagate = False
    日志格式 = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    控制台处理器 = logging.StreamHandler()
    控制台处理器.setFormatter(日志格式)
    日志器.addHandler(控制台处理器)
    日志目录 = "日志文件夹"
    os.makedirs(日志目录, exist_ok=True)
    日志文件 = os.path.join(日志目录, f"运行日志_{datetime.now().strftime('%Y%m%d')}.log")
    文件处理器 = logging.FileHandler(日志文件, encoding="utf-8")
    文件处理器.setFormatter(日志格式)
    日志器.addHandler(文件处理器)
    return 日志器

日志器 = 配置日志器()

def 函数日志(func):
    @wraps(func)
    def 包装函数(*args, **kwargs):
        函数名 = func.__name__
        日志器.info(f"【开始执行】函数：{函数名}，传入参数：{args + tuple(kwargs.values())}")
        开始时间 = time.time()
        try:
            结果 = func(*args, **kwargs)
            日志器.info(f"【执行成功】函数：{函数名}，返回结果：{结果}")
            return 结果
        except Exception as 异常:
            日志器.error(f"【执行出错】函数：{函数名}，错误原因：{str(异常)}")
            raise
        finally:
            耗时 = round(time.time() - 开始时间, 2)
            日志器.info(f"【执行结束】函数：{函数名}，总耗时：{耗时}秒\n")
    
    return 包装函数

棋盘尺寸 = 15
空位置 = 'あ'
黑棋 = 'α'
白棋 = 'β'

def 初始化棋盘():
    棋盘 = []
    for _ in range(棋盘尺寸):
        行 = [空位置 for _ in range(棋盘尺寸)]
        棋盘.append(行)
    return 棋盘

def 打印棋盘(棋盘):
    os.system('cls' if os.name == 'nt' else 'clear')
    x_打字机('  ' + ' '.join([str(列号).rjust(1) for 列号 in range(棋盘尺寸)]))
    for 行号 in range(棋盘尺寸):
        x_打字机(f'{行号:2}' + ' '.join(棋盘[行号]))
    x_打字机("\n输入 '悔棋' 可撤回上一步，输入坐标则落子")

def 判断胜利(棋盘, 落子行, 落子列, 当前玩家):
    方向集合 = [
        [(0, 1), (0, -1)],
        [(1, 0), (-1, 0)],
        [(1, 1), (-1, -1)],
        [(1, -1), (-1, 1)]
    ]

    for 方向对 in 方向集合:
        连续计数 = 1
        for 行偏移, 列偏移 in 方向对:
            新行 = 落子行 + 行偏移
            新列 = 落子列 + 列偏移
            while 0 <= 新行 < 棋盘尺寸 and 0 <= 新列 < 棋盘尺寸 and 棋盘[新行][新列] == 当前玩家:
                连续计数 += 1
                新行 += 行偏移
                新列 += 列偏移
        if 连续计数 >= 5:
            return True
    return False

def 获取输入(当前玩家):
    while True:
        x_打字机(f"\n{当前玩家} 方操作（行 列 / 悔棋）：")
        输入内容 = input().strip()
        if 输入内容 == '悔棋':
            return '悔棋'
        try:
            落子行, 落子列 = map(int, 输入内容.split())
            if 0 <= 落子行 < 棋盘尺寸 and 0 <= 落子列 < 棋盘尺寸:
                return 落子行, 落子列
            else:
                x_打字机(f"坐标超出范围！请输入 0-{棋盘尺寸-1} 之间的数")
        except ValueError:
            x_打字机("输入格式错误！请输入 行号 列号 或 输入 悔棋")

def 终函数():
    棋盘 = 初始化棋盘()
    当前玩家 = 黑棋
    历史记录 = []
    x_打字机("=== 带悔棋功能的控制台五子棋 ===")
    x_打字机(f"棋盘尺寸：{棋盘尺寸}x{棋盘尺寸}")
    x_打字机("落子格式：输入 行号 列号（例如：7 7），输入 悔棋 可撤回上一步\n")

    while True:
        打印棋盘(棋盘)
        输入结果 = 获取输入(当前玩家)
        
        if 输入结果 == '悔棋':
            if not 历史记录:
                x_打字机("没有可撤回的步骤！")
                continue
            # 恢复上一步棋盘状态
            上一步行, 上一步列 = 历史记录.pop()
            棋盘[上一步行][上一步列] = 空位置
            # 切换回上一个玩家
            当前玩家 = 黑棋 if 当前玩家 == 白棋 else 白棋
            x_打字机("已撤回上一步！")
            continue
        
        落子行, 落子列 = 输入结果
        if 棋盘[落子行][落子列] != 空位置:
            x_打字机("该位置已有棋子！请重新操作")
            continue
        
        # 落子并记录历史
        棋盘[落子行][落子列] = 当前玩家
        历史记录.append((落子行, 落子列))
        
        # 判断胜负
        if 判断胜利(棋盘, 落子行, 落子列, 当前玩家):
            打印棋盘(棋盘)
            x_打字机(f"\n{当前玩家} 方获胜！游戏结束")
            break
        
        # 判断平局
        if all(空位置 not in 行 for 行 in 棋盘):
            打印棋盘(棋盘)
            x_打字机("\n平局！棋盘已满")
            break
        
        # 切换玩家
        当前玩家 = 白棋 if 当前玩家 == 黑棋 else 黑棋
    
@函数日志        
def box():    
    for i in tqdm(range(1),desc="计算器启动中",unit="秒",leave=False):
        for j in tqdm(range(5),desc="界面搭建中",unit="秒",leave=False):
            for b in tqdm(range(100),desc="代码运行中",unit="秒",leave=False):
                time.sleep(0.0005)
    欢迎语 = render("HELLO!", font="3d", colors=["blue"])
    print(f"{欢迎语}\n")
    开头询问=develop_input('是否开始使用工具箱')
    开始使用时间=datetime.now()
    while 开头询问=="是":
        循环询问=develop_input('是否继续使用工具箱')
        if 循环询问!="否":
            develop_print("欢迎使用Python中文工具箱1.1版本")
            计算内容=develop_input("""请输入您想要进行的计算类型：
1. 三角函数    2. 阶乘        3. 自然底数    4. 微积分      5. 基本图形
6. 四则运算    7. 平均值      8. 解方程      9. 质数检测器
10. 矩阵运算   11. 复数基本运算 12. 猜数字     13. 杨辉三角生成器
14. 多语言翻译 15. 无理数查看   16. 特殊函数计算""")
        # 三角函数计算
            if 计算内容 == "三角函数" or 计算内容 == "1":
                名称=develop_input("请输入你要计算的三角函数")
                角度=develop_input("输入角度或返回值")
                develop_print(str(zlytrigonometric_functions(名称,int(角度))))
        # 阶乘计算
            elif 计算内容 == "阶乘" or 计算内容 == "2":
                问=develop_input('是否开始使用(阶乘功能):')
                while 问=="是":
                    询=develop_input('是否继续使用(阶乘功能):')
                    if 询=="是":        
                        阶乘数字=develop_input("请输入你想要计算阶乘的数字：")
                        develop_print("您要的数字的阶乘为：" + str(zlyfactorial(int(阶乘数字))))
                    elif  询=="否" :
                        develop_print("感谢你的使用")  
                        break 
        # 自然底数计算
            elif 计算内容 == "自然底数" or 计算内容 == "3":
                打字机('是否开始使用(自然底数功能):')
                问=input()
                while 问=="是":
                    打字机('是否继续使用(自然底数功能):')
                    询=input()
                    if 询=="是":
                        打字机("你是想要计算e的次方还是自然对数：")
                        计算类型 = input()
                        if 计算类型 == "e的次方":
                            打字机("输入你要的次方值")
                            次方 = input()
                            计算结果 = str(math.exp(int(次方)))
                            打字机("您要的计算结果为：" + 计算结果)
                        elif 计算类型 == "自然对数":
                            打字机("输入你想要的数值：")
                            数值 = input()
                            计算结果 = str(math.log(int(数值)))
                            打字机("您要的计算结果为：" + 计算结果)
                        else:
                            打字机("抱歉，暂时没有你想要的功能")
                    elif  询=="否" :
                        打字机("感谢你的使用")  
                        break         

        # 微积分计算
            elif 计算内容 == "微积分" or 计算内容 == "4":
                打字机('是否开始使用(微积分功能):')
                问=input()
                while 问=="是":
                    打字机('是否继续使用(微积分功能):')
                    询=input()
                    if 询=="是":
                        x = sp.Symbol('x')
                        打字机("输入您的表达式：")
                        表达式 = sp.sympify(input())
                        打字机("请输入你想要的计算功能(导数,定积分,不定积分,二重积分,三重积分,极限,偏导,泰勒近似)")
                        计算类型 = input()
                        if 计算类型 == "导数":
                             导数结果 = sp.diff(表达式, x)
                             打字机(f"函数{表达式}的导数是{导数结果}")
                        elif 计算类型 == "定积分":
                            打字机("输入积分下限")
                            下限 = input()
                            打字机("输入积分上限")
                            上限 = input()
                            定积分结果 = sp.integrate(表达式, (x, 下限, 上限))
                            打字机(f"函数{表达式}在区间[{下限}, {上限}]上的定积分是{定积分结果}")
                        elif 计算类型 == "不定积分":
                            不定积分结果 = sp.integrate(表达式, x)
                            打字机(f"函数{表达式}的不定积分是{不定积分结果}")
                        elif 计算类型 == "二重积分":
                            x, y = sp.symbols('x y')
                            打字机("请输入y的下限")
                            y下限 = input()
                            打字机("请输入x的下限")
                            x下限 = input()
                            打字机("请输入x的上限")
                            x上限 = input()
                            二重积分结果 = sp.integrate(sp.integrate(表达式, (y, y下限, x)), (x, x下限, x上限))
                            打字机("二重积分的结果为：" + str(二重积分结果))
                        elif 计算类型 == "三重积分":
                            x, y, z = sp.symbols('x y z')
                            打字机("输入y下限：")
                            y下限 = input()
                            打字机("输入z下限：")
                            z下限 = input()
                            打字机("输入x上限：")
                            x上限 = input()
                            三重积分结果 = sp.integrate(sp.integrate(sp.integrate(表达式, (z, z下限, y)), (y, y下限, x)), (x, x上限, 1))
                            打字机("三重积分的结果为：" + str(三重积分结果))
                        elif 计算类型 == "极限":
                            x = sp.symbols('x')
                            打字机("输入极限趋近值：")
                            趋近值 = input()
                            极限结果 = sp.limit(表达式, x, 趋近值)
                            打字机("极限结果为：" + str(极限结果))
                        elif 计算类型 == "偏导":
                            x, y = sp.symbols('x y')
                            打字机("请输入偏导对象(x或y)")
                            偏导对象 = input()
                            if 偏导对象 == "x":
                                x偏导 = sp.diff(表达式, x)
                                打字机(f"函数f(x, y) = {表达式}")
                                打字机(f"∂f/∂x = {x偏导}")
                                打字机("请输入x值")
                                x值 = input()
                                打字机("请输入y值")
                                y值 = input()
                                x偏导结果 = x偏导.subs([(x, x值), (y, y值)])
                                打字机(f"函数f(x,y)={表达式}在({x值},{y值})处，∂f/∂x = {x偏导结果}")
                            elif 偏导对象 == "y":
                                y偏导 = sp.diff(表达式, y)
                                打字机(f"函数f(x, y) = {表达式}")
                                打字机(f"∂f/∂y = {y偏导}")
                                打字机("请输入x值")
                                x值 = input()
                                打字机("请输入y值")
                                y值 = input()
                                y偏导结果 = y偏导.subs([(x, x值), (y, y值)])
                                打字机(f"函数f(x,y)={表达式}在({x值},{y值})处，∂f/∂y = {y偏导结果}")
                            else:
                                打字机("抱歉，暂时没有你想要的功能")
                     
                        elif 计算类型 == "泰勒近似":
                            def 泰勒级数(表达式, 变量, 展开点, 阶数):
                                return sp.summation(sp.diff(表达式, 变量, k).subs(变量, 展开点) / sp.factorial(k) * (变量 - 展开点)**k for k in range(阶数 + 1))
                            x = sp.Symbol('x')
                            打字机("输入在何处近似(如x=0时输入0)：")
                            展开点 = input()
                            打字机("输入几阶导：")
                            阶数 = input()
                            泰勒结果 = 泰勒级数(表达式, x, int(展开点), int(阶数))
                            打字机(f"f(x)在x={展开点}处的{阶数}阶泰勒展开式：")
                            打字机(str(泰勒结果) + '\n')
                    elif  询=="否" :
                        打字机("感谢你的使用")  
                        break    

            # 基本图形计算
            elif 计算内容 == "基本图形" or 计算内容 == "5":
                打字机("请输入你想求的内容(周长,面积,体积)：")
                计算类型 = input()
                if 计算类型 == "周长":
                    打字机("输入你想求的图形(正方形,长方形,圆)：")
                    图形类型 = input()
                    if 图形类型 == "正方形":
                        打字机("输入正方形的边长：")
                        边长 = float(input())
                        周长 = str(边长 * 4)
                        打字机("您要的正方形的周长为" + 周长)
                    elif 图形类型 == "长方形":
                        打字机("输入长方形的长：")
                        长 = float(input())
                        打字机("输入长方形的宽：")
                        宽 = float(input())
                        周长 = str(2 * (长 + 宽))
                        打字机("您要的长方形的周长为" + 周长)
                    elif 图形类型 == "圆":
                        打字机("输入圆的半径：")
                        半径 = float(input())
                        周长 = str(π * 半径 * 2)
                        打字机("您要的圆的周长为" + 周长)
                    else:
                        打字机("抱歉，暂时没有你想要的功能")
                elif 计算类型 == "面积":
                    打字机("输入你想求的图形(正方形,长方形,圆,三角形,直角梯形)：")
                    图形类型 = input()
                    if 图形类型 == "正方形":
                        打字机("输入正方形的边长：")
                        边长 = float(input())
                        面积 = str(边长 ** 2)
                        打字机("您要的正方形的面积为" + 面积)
                    elif 图形类型 == "长方形":
                        打字机("输入长方形的长：")
                        长 = float(input())
                        打字机("输入长方形的宽：")
                        宽 = float(input())
                        面积 = str(长 * 宽)
                        打字机("您要的长方形的面积为" + 面积)
                    elif 图形类型 == "圆":
                        打字机("输入圆的半径：")
                        半径 = float(input())
                        面积 = str(半径 ** 2 * π)
                        打字机("您要的圆的面积为" + 面积)
                    elif 图形类型 == "三角形":
                        打字机("输入三角形的高：")
                        高 = float(input())
                        打字机("输入三角形的底：")
                        底 = float(input())
                        面积 = str(高 * 底 * 0.5)
                        打字机("您要的三角形的面积为" + 面积)
                    elif 图形类型 == "直角梯形":
                        打字机("输入直角梯形的高：")
                        高 = float(input())
                        打字机("输入直角梯形的上底：")
                        上底 = float(input())
                        打字机("输入直角梯形的下底：")
                        下底 = float(input())
                        面积 = str((上底 + 下底) * 高 * 0.5)
                        打字机("您要的直角梯形的面积为" + 面积)
                    else:
                        打字机("抱歉，暂时没有你想要的功能")
                elif 计算类型 == "体积":
                    打字机("输入你想求的图形(正方体,长方体,圆柱,圆锥)：")
                    图形类型 = input()
                    if 图形类型 == "正方体":
                        打字机("输入正方体的边长：")
                        边长 = float(input())
                        体积 = str(边长 ** 3)
                        打字机("您要的正方体的体积为" + 体积)
                    elif 图形类型 == "长方体":
                        打字机("输入长方体的长：")
                        长 = float(input())
                        打字机("输入长方体的宽：")
                        宽 = float(input())
                        打字机("输入长方体的高：")
                        高 = float(input())
                        体积 = str(长 * 宽 * 高)
                        打字机("您要的长方体的体积为" + 体积)
                    elif 图形类型 == "圆柱":
                        打字机("输入圆柱的高：")
                        高 = float(input())
                        打字机("输入圆的半径：")
                        半径 = float(input())
                        体积 = str(高 * 半径 ** 2 * π)
                        打字机("您要的圆柱的体积为" + 体积)
                    elif 图形类型 == "圆锥":
                        打字机("输入圆锥的高：")
                        高 = float(input())
                        打字机("输入圆的半径：")
                        半径 = float(input())
                        体积 = str(高 * 半径 ** 2 * π / 3)
                        打字机("您要的圆锥的体积为" + 体积)
                    else:
                        打字机("抱歉，暂时没有你想要的功能")
                else:
                    打字机("抱歉，暂时没有你想要的功能")

        # 四则运算
            elif 计算内容 == "四则运算" or 计算内容 == "6":
                打字机("请输入初始值")
                结果 = float(input(""))
                while True:
                    打字机("输入四则运算类型(等于结束)")
                    运算类型 = input()
                    if 运算类型 == "加":
                        打字机("输入加数")
                        数值 = float(input())
                        结果 += 数值
                        打字机("您要的值为" + str(结果))
                    elif 运算类型 == "减":
                        打字机("输入减数")
                        数值 = float(input())
                        结果 -= 数值
                        打字机("您要的值为" + str(结果))
                    elif 运算类型 == "乘":
                        打字机("输入乘数")
                        数值 = float(input())
                        结果 *= 数值
                        打字机("您要的值为" + str(结果))
                    elif 运算类型 == "除":
                        try:
                            打字机("请输入除数：")
                            数值 = float(input())
                            if 数值 == 0:
                                raise ZeroDivisionError("除数不能为零")
                            结果 = 结果 / 数值
                            打字机("您要的值为" + str(结果))
                        except ZeroDivisionError:
                            打字机("错误：除数不能为0，请重新输入！")
                        except ValueError:
                            打字机("错误：请输入有效的数字！")
                    elif 运算类型 == "等于":
                        打字机("您要的值为" + str(结果))
                        break
                    else:
                        打字机("未找到您要的计算，请重试")
                        打字机("当前值为" + str(结果))
    
            # 平均值计算
            elif 计算内容 == "平均值" or 计算内容 == "7":
                try:
                    总和 = 0
                    计数 = 0
                    打字机("请输入数字(输入a停止)")
                    输入 = input()
                    while 输入 != 'a':
                        数值 = float(输入)
                        总和 += 数值
                        计数 += 1
                        打字机("请输入数字(输入a停止)")
                        输入 = input()
                    if 计数 == 0:
                        平均值 = 0
                    else:
                        平均值 = 总和 / 计数
                    打字机("您要的数字的平均值" + str(平均值))
                except ZeroDivisionError:
                    打字机("错误：除数不能为0，请重新输入！")
                except ValueError:
                    打字机("错误：请输入有效的数字！")

        # 一元二次方程求解
            elif 计算内容 == "解方程" or 计算内容 == "8":
                打字机("请输入方程类型:(一元一次方程，一元二次方程，二元一次方程组)")
                方程类型=input("")
                if 方程类型=="一元二次方程":
                    打字机("请输入二次项系数 a：")
                    a = float(input())
                    打字机("请输入一次项系数 b：")
                    b = float(input())
                    打字机("请输入常数项 c：")
                    c = float(input())
                    判别式 = b**2 - 4*a*c
                    if 判别式 > 0:
                        根1 = (-b + math.sqrt(判别式)) / (2*a)
                        根2 = (-b - math.sqrt(判别式)) / (2*a)
                        打字机(f"方程有两个不同的实根：X1 = {根1}, X2 = {根2}")
                    elif 判别式 == 0:
                        根 = -b / (2*a)
                        打字机(f"方程有一个实根（重根）：x = {根}")
                    else:
                        实部 = -b / (2*a)
                        虚部 = math.sqrt(-判别式) / (2*a)
                        打字机(f"方程有两个共扼复根：x1 = {实部} + {虚部}i, x2 = {实部} - {虚部}i")
                elif 方程类型=="一元一次方程":
                    打字机('输入斜率：')
                    k=float(input(''))
                    打字机('输入截率：')       
                    b=float(input(''))
                    打字机('输入方程右边值')
                    c=float(input(''))
                    x=str((c-b)/k)
                    打字机(f'您要的x值为:{x}')
                elif 方程类型=="二元一次方程组":
                    def 解二元一次方程组(a1, b1, c1, a2, b2, c2):
                        系数行列式D = a1 * b2 - a2 * b1
                        x替换行列式Dx = c1 * b2 - c2 * b1
                        y替换行列式Dy = a1 * c2 - a2 * c1

                        if 系数行列式D != 0:
                            x解 = x替换行列式Dx / 系数行列式D
                            y解 = y替换行列式Dy / 系数行列式D
                            return 打字机(f"方程组有唯一解：x = {x解:.2f}, y = {y解:.2f}")
                        else:
                            if x替换行列式Dx == 0 and y替换行列式Dy == 0:
                                if b1 != 0:
                                    return 打字机(f"方程组有无穷多解：x = t, y = ({c1 - a1}t + {c1})/{b1}（t为任意实数）")
                                elif a1 != 0:
                                    return 打字机(f"方程组有无穷多解：y = t, x = ({c1 - b1}t + {c1})/{a1}（t为任意实数）")
                                else:
                                    return 打字机("方程组有无穷多解（x、y均为任意实数）")
                            else:
                                return 打字机("方程组无解")

                    打字机("请输入第一个方程的x系数（a1）：")
                    a1 = float(input(""))
                    打字机("请输入第一个方程的y系数（b1）：")
                    b1 = float(input(""))
                    打字机("请输入第一个方程的常数项（c1）：")
                    c1 = float(input(""))
                    打字机("请输入第二个方程的x系数（a2）：")
                    a2 = float(input(""))
                    打字机("请输入第二个方程的y系数（b2）：")
                    b2 = float(input(""))
                    打字机("请输入第二个方程的常数项（c2）：")
                    c2 = float(input(""))
                    计算结果 = 解二元一次方程组(a1, b1, c1, a2, b2, c2)

            # 质数检测器
            elif 计算内容 == "质数检测器" or 计算内容 == "9":
                def 找乘积组合(数字):
                    打字机(f"\n{数字}，可由以下数字相乘得到：")
                    for 因数 in range(1, int(数字**0.5) + 1):
                        if 数字 % 因数 == 0:
                            另一个因数 = 数字 // 因数
                            打字机(f"({因数}) × ({另一个因数}) = ({数字})")
    
                def 质数检测器(数字):
                    if 数字 <= 1:
                        return False
                    elif 数字 <= 3:
                        return True
                    elif 数字 % 2 == 0 or 数字 % 3 == 0:
                        return False
                    i = 5
                    while i * i <= 数字:
                        if 数字 % i == 0 or 数字 % (i + 2) == 0:
                            return False
                        i += 6
                    return True
    
                打字机("请输入一个整数：")
                检测数字 = int(input())
                if 质数检测器(检测数字):
                    打字机(f"检测数字{检测数字}是质数")
                    打字机(f"质数仅能由 1 × {检测数字} = {检测数字} 得到")
                else:
                    打字机(f"{检测数字}不是质数")
                    找乘积组合(检测数字)
    
        # 矩阵运算
            elif 计算内容 == "矩阵运算" or 计算内容 == "10":
                def 创建矩阵(矩阵名称):
                    打字机(f"请输入{矩阵名称}的行数和列数，用逗号分隔（例如：2,3）：")
                    尺寸 = input().split(',')
                    行数 = int(尺寸[0])
                    列数 = int(尺寸[1])
                    矩阵 = []
                    打字机(f"请输入{矩阵名称}的元素，每行的元素用逗号分隔：")
                    for i in range(行数):
                        while True:
                            行 = input(f"第{i+1}行：").split(',')
                            if len(行) == 列数:
                                try:
                                    矩阵.append([float(x) for x in 行])
                                    break
                                except ValueError:
                                    打字机("输入有误，请输入数字。")
                            else:
                                打字机(f"请输入{列数}个元素。")
                    return 矩阵, 行数, 列数

                打字机("请选择矩阵运算类型(加法,减法,乘法,求逆,行列式):")
                运算类型 = input()

                if 运算类型 in ["加法", "减法", "乘法"]:
                    矩阵A, 行数A, 列数A = 创建矩阵("矩阵A")
                    矩阵B, 行数B, 列数B = 创建矩阵("矩阵B")

                    if 运算类型 == "加法":
                        if 行数A != 行数B or 列数A != 列数B:
                            打字机("错误：两个矩阵的行数或列数不相同，无法相加。")
                        else:
                            结果矩阵 = [[矩阵A[i][j] + 矩阵B[i][j] for j in range(列数A)] for i in range(行数A)]
                            打字机("\n矩阵A + 矩阵B 的结果是：")
                    elif 运算类型 == "减法":
                        if 行数A != 行数B or 列数A != 列数B:
                            打字机("错误：两个矩阵的行数或列数不相同，无法相减。")
                        else:
                            结果矩阵 = [[矩阵A[i][j] - 矩阵B[i][j] for j in range(列数A)] for i in range(行数A)]
                            打字机("\n矩阵A - 矩阵B 的结果是：")
                    elif 运算类型 == "乘法":
                        if 列数A != 行数B:
                            打字机("错误：第一个矩阵的列数不等于第二个矩阵的行数，无法相乘。")
                        else:
                            结果矩阵 = []
                            for i in range(行数A):
                                新行 = []
                                for j in range(列数B):
                                    总和 = 0
                                    for k in range(len(矩阵B)):
                                        总和 += 矩阵A[i][k] * 矩阵B[k][j]
                                    新行.append(总和)
                                结果矩阵.append(新行)
                            打字机("\n矩阵A × 矩阵B 的结果是：")
                    if '结果矩阵' in locals():
                        for 行 in 结果矩阵:
                            打字机(' '.join(map(str, 行)))

                elif 运算类型 == "求逆":
                    矩阵A, 行数A, 列数A = 创建矩阵("矩阵A")
                    if 行数A != 列数A:
                        打字机("错误：只有方阵才能求逆。")
                    else:
                        try:
                            矩阵A_sympy = sp.Matrix(矩阵A)
                            逆矩阵 = 矩阵A_sympy.inv()
                            打字机("\n矩阵A的逆矩阵是：")
                            打字机(str(逆矩阵))
                        except sp.SingularMatrixError:
                            打字机("错误：该矩阵是奇异矩阵，无法求逆。")

                elif 运算类型 == "行列式":
                    矩阵A, 行数A, 列数A = 创建矩阵("矩阵A")
                    if 行数A != 列数A:
                        打字机("错误：只有方阵才有行列式。")
                    else:
                        矩阵A_sympy = sp.Matrix(矩阵A)
                        行列式值 = 矩阵A_sympy.det()
                        打字机(f"\n矩阵A的行列式值是：{行列式值}")

                else:
                    打字机("错误：不支持的矩阵运算类型。")
        
            elif 计算内容 == "复数基本运算" or 计算内容 == "11":
                打字机("请输入实部值")
                实部值 = float(input(""))
                打字机("请输入虚部值")
                虚部值 = float(input(""))
                打字机(f"\n您输入的初始复数为{实部值}+{虚部值}i")
                while True:
                    打字机("输入运算类型(等于结束)")
                    运算类型 = input()
                    if 运算类型 == "加":
                        打字机("输入需要加的实部")
                        新实部 = float(input())
                        实部值 += 新实部
                        打字机("输入需要加的虚部")
                        新虚部 = float(input())
                        虚部值 += 新虚部
                        打字机(f"\n您输入的初始复数为{实部值}+{虚部值}i")
                    elif 运算类型 == "减":
                        打字机("输入需要减的实部")
                        新实部 = float(input())
                        实部值 -= 新实部
                        打字机("输入需要减的虚部")
                        新虚部 = float(input())
                        虚部值 -= 新虚部
                        打字机(f"\n您输入的初始复数为{实部值}+{虚部值}i")
                    elif 运算类型 == "乘":
                        打字机("输入需要乘的实部")
                        新实部 = float(input())
                        打字机("输入需要减的虚部")
                        新虚部 = float(input())
                        实部值=实部值*新实部-新虚部*虚部值
                        虚部值=新虚部*实部值+新实部*虚部值
                        打字机(f"\n您输入的初始复数为{实部值}+{虚部值}i")
                    elif 运算类型 == "除":
                        try:
                            打字机("请输入要除的实部：")
                            新实部 = float(input())
                            打字机("请输入要除的虚部：")
                            新虚部 = float(input())
                            if 新虚部 == 0:
                                raise ZeroDivisionError("除数不能为零")
                            实部值=(实部值*新实部+虚部值*新虚部)/(新实部**2+新虚部**2)
                            虚部值=(虚部值*新实部-实部值*新虚部)/(新实部**2+新虚部**2)
                            打字机(f"\n您输入的初始复数为{实部值}+{虚部值}i")
                        except ZeroDivisionError:
                            打字机("错误：除数不能为0，请重新输入！")
                        except ValueError:
                            打字机("错误：请输入有效的数字！")
                    elif 运算类型 == "等于":
                        打字机(f"\n您输入的初始复数为{实部值}+{虚部值}i")
                        break
                    else:
                        打字机("未找到您要的计算，请重试")
                        打字机(f"\n您输入的初始复数为{实部值}+{虚部值}i")
            
            elif 计算内容=="猜数字" or 计算内容=="12":
                def 猜数字游戏():
                    目标数字 = random.randint(1, 100)
                    剩余次数 = 7
                    打字机("我想了一个1到100之间的数字，你有7次机会猜出它～")
    
                    while 剩余次数 > 0:
                        try:
                            玩家猜测 = 打字机(f"请输入你的猜测（还剩{剩余次数}次机会）：")
                            玩家猜测 =int(input(''))
                            剩余次数 -= 1
                
                            if 玩家猜测 < 目标数字:
                                打字机("猜小了哦！再试试更大的数～")
                            elif 玩家猜测 > 目标数字:
                                打字机("猜大了哦！再试试更小的数～")
                            else:
                                打字机(f"太棒了！你猜对了！答案就是{目标数字}，用了{7 - 剩余次数}次机会～")
                                return
            
                            if 剩余次数 == 0:
                                打字机(f"机会用完啦，正确答案是{目标数字}，下次再挑战吧！")
                        except ValueError:
                            打字机("请输入一个1到100之间的整数哦～")

                猜数字游戏()
            elif 计算内容=="杨辉三角生成器" or 计算内容=="13":    
                def 生成杨辉三角(n):
                    if n <= 0 or not isinstance(n, int):
                        return 打字机("请输入正整数作为行数")
    
                    三角 = []
                    for 行号 in range(n):
                        行 = [1] * (行号 + 1)
                        for j in range(1, 行号):
                            行[j] = 三角[行号 - 1][j - 1] + 三角[行号 - 1][j]
                        三角.append(行)
                    return 三角

                def 打印杨辉三角(n):
                    三角 = 生成杨辉三角(n)
                    单元格宽度 = 4
                    总列数 = n
    
                    最大总宽度 = 总列数 * 单元格宽度
    
                    for 行号 in range(n):
                        行 = 三角[行号]
                        行字符串 = ""
                        for 数字 in 行:
                            行字符串 += f"{数字:^{单元格宽度}}"
                        前导空格 = " " * ((最大总宽度 - len(行字符串)) // 2)
                        print(前导空格 + 行字符串)

                打字机("输入你想要打印的行数：")
                行数=int(input(''))
                打印杨辉三角(行数)
    
            elif 计算内容=="韩镇宇"or 计算内容=="老鼠":
                打字机("恭喜你解锁了隐藏款计算器")
                打字机('是否开始使用')
                询问=input()
                while 询问!='否' or 询问!='不':
                    打字机("""
请输入您想要进行的计算类型：
1. 三角函数      2. 反三角函数      3. 双曲三角函数      4. 反双曲三角函数
5. 阶乘          6. 自然底数        7. 微积分            8. 基本图形
9. 四则运算      10. 平均值        11. 解方程      12. 质数检测器
13. 矩阵运算     14. 复数基本运算   15. 猜数字          16. 杨辉三角生成器
17.多语言翻译      18.无理数查看    19.特殊函数计算""")
                    计算内容_1 = input()
                    if 计算内容_1!="退出":
                        打字机("还钱!!!!!!!")
                    else:
                        打字机('谢谢使用,快点还钱')
                        break 
            
            elif 计算内容=="黄宇豪" or 计算内容=="鹅鹅鹅":
                打字机("你好啊！恭喜解锁隐藏礼物")
                打字机('请输入一个数字(100到1500)')
                题目数量=int(input())
                def 生成加减题目(题目数量):
                    打字机(f"\n{题目数量}道加减法题目：")
                    for i in range(题目数量):
                        数1 = random2.randint(10, 99)
                        数2 = random2.randint(10, 99)
                        if random2.choice(["加", "减"]) == "加":
                            打字机(f"{i+1}. {数1} + {数2} = ？")
                        else:
                            if 数1 < 数2:
                                数1, 数2 = 数2, 数1  
                            x_打字机(f"{i+1}. {数1} - {数2} = ？")
                for i in tqdm(range(100),desc="加载礼物中"):
                    time.sleep(0.1)            
                生成加减题目(题目数量)                      
            
            
            elif 计算内容=="0125":
                打字机('☺️☺️☺️☺️恭喜你发现了隐藏功能☺️☺️☺️☺️')
                def 清屏():
                    if sys.platform.startswith('win'):
                        os.system('cls')
                    else:
                        os.system('clear')

                def 绘制游戏界面(蛇, 食物, 得分, 宽度, 高度, 当前方向):
                    清屏()
                    print('+' + '-' * 宽度 + '+')
                    for y in range(1, 高度 + 1):
                        行 = '|'
                        for x in range(1, 宽度 + 1):
                            if (x, y) == 蛇[0]:
                                行 += 'O'
                            elif (x, y) in 蛇:
                                行 += 'o'
                            elif (x, y) == 食物:
                                行 += 'π'
                            else:
                                行 += ' '
                        行 += '|'
                        print(行)
                    print('+' + '-' * 宽度 + '+')
                    打字机('☺️☺️☺️☺️恭喜你发现了隐藏功能——贪吃蛇☺️☺️☺️☺️')
                    打字机('注：上下方向会冲突，左右反向会冲突(即按完w后不能按s，按完a后不能按d)')
                    打字机(f'得分：{得分} | 当前方向：{当前方向}')
                    打字机('操作：输入 W/S/A/D 后按回车（每输入一次蛇移动一步），按 Q 退出')
                def 游戏主逻辑():
                    宽度 = 20
                    高度 = 10
        
                    蛇 = deque()
                    初始X = 宽度 // 2
                    初始Y = 高度 // 2
                    蛇.append((初始X, 初始Y))
                    蛇.append((初始X - 1, 初始Y))
                    蛇.append((初始X - 2, 初始Y))
    
                    食物 = (random.randint(1, 宽度), random.randint(1, 高度))
                    while 食物 in 蛇:
                        食物 = (random.randint(1, 宽度), random.randint(1, 高度))
        
                    当前方向 = '右'
                    得分 = 0
                    游戏结束 = False
    
                    while not 游戏结束:
                        绘制游戏界面(蛇, 食物, 得分, 宽度, 高度, 当前方向)
                        打字机('请输入方向：')
                        按键 = input('').strip().lower()
                        # 更新方向（仅在输入有效方向时修改）
                        if 按键 == 'w' and 当前方向 != '下':
                            当前方向 = '上'
                        elif 按键 == 's' and 当前方向 != '上':
                            当前方向 = '下'
                        elif 按键 == 'a' and 当前方向 != '右':
                            当前方向 = '左'
                        elif 按键 == 'd' and 当前方向 != '左':
                            当前方向 = '右'
                        elif 按键 == 'q':
                            游戏结束 = True
        
                        if not 游戏结束:
                        # 按当前方向移动一步
                            蛇头X, 蛇头Y = 蛇[0]
                            if 当前方向 == '上':
                                新蛇头 = (蛇头X, 蛇头Y - 1)
                            elif 当前方向 == '下':
                                新蛇头 = (蛇头X, 蛇头Y + 1)
                            elif 当前方向 == '左':
                                新蛇头 = (蛇头X - 1, 蛇头Y)
                            else:
                                新蛇头 = (蛇头X + 1, 蛇头Y)
            
                            # 碰撞检测
                            if (新蛇头[0] < 1 or 新蛇头[0] > 宽度 or
                                新蛇头[1] < 1 or 新蛇头[1] > 高度 or
                                新蛇头 in 蛇):
                                游戏结束 = True
                            else:
                                蛇.appendleft(新蛇头)
                                # 检测是否吃到食物
                                if 新蛇头 == 食物:
                                    得分 += 10
                                    食物 = (random.randint(1, 宽度), random.randint(1, 高度))
                                    while 食物 in 蛇:
                                        食物 = (random.randint(1, 宽度), random.randint(1, 高度))
                                else:
                                    蛇.pop()
    
                    清屏()
                    打字机('游戏结束！')
                    打字机(f'最终得分：{得分}')

                if __name__ == '__main__':
                    打字机('是否开始游玩:')
                    问=input()
                    while 问=="是":
                        打字机('是否来一把:')
                        询=input()
                        if 询=="是": 
                            游戏主逻辑()
                        elif  询=="否" :
                            打字机("感谢你的使用")  
                            break     
            elif 计算内容=="多语言翻译" or 计算内容=="14":
                语言={
                "中文":"zh",
                "英语":"en",
                "日语":"ja",
                "韩语":"ko",
                "法语":"fr",
                "德语":"de",
                '西班牙语':'es',
                "俄语":"ru",
                "意大利语":"it",
                "葡萄牙语":"pt",
                "阿拉伯语":"ar",
                "荷兰语":"nl",
                "瑞典语":"sv",
                "土耳其语":"tr",
                "越南语":"vi",
                "蒙古语":"mn"
            }
                def 显示支持语言菜单():
                    打字机('=== 支持语言 ===')
                    for i,(name,code) in enumerate(语言.items(),1):#enumerate的作用是给列表定义初始下标
                        打字机(f'{i}.{name}({code})\n')
                def 翻译():
                    打字机('请选择被翻译文本的语言')
                    显示支持语言菜单()
                    打字机('输入对应语言序号:')
                    语言序号=int(input())-1
                    语言名=list(语言.keys())[语言序号]
                    语言代码=语言[语言名]
                    打字机('\n选择翻译后语言:')  
                    显示支持语言菜单()
                    打字机('输入对应语言序号:')
                    目标语言序号=int(input())-1
                    目标语言名=list(语言.keys())[目标语言序号]
                    目标语言代码=语言[目标语言名]
                    打字机(f"\n请输入要从「{语言名}」翻译成「{目标语言名}」的文本：")
                    待翻译文本=input()
                    try:
                        translator=Translator(from_lang=语言代码,to_lang=目标语言代码)
                        翻译结果=translator.translate(待翻译文本)
                        打字机(f"\n=== 翻译结果 ===")
                        打字机(f"原文本：{待翻译文本}")
                        打字机(f"{语言名} → {目标语言名}：{翻译结果}")
                    except Exception as e:
                        打字机(f'翻译失败,错误{e}')
                if __name__ =='__main__' :
                    翻译() 
            elif 计算内容=="无理数查看" or 计算内容=="15"  :
                打字机('是否开始使用(无理数查看功能):')
                问=input()
                while 问=="是":
                    打字机('是否继续使用(无理数查看功能):')
                    询=input()
                    if 询=="是": 
                        try:
                            打字机('选择你要查看的无理数:π(输入pi),e,某一根号数(输入"根")')
                            无理数=input() 
                            if 无理数=="pi" or 无理数=="π":
                                打字机("输入你想要的精度(从整数算起)")
                                精度=int(input())
                                mp.dps=精度
                                打字机(str(mp.pi))
                            elif 无理数=="e":
                                打字机("输入你想要的精度(从整数算起)")
                                精度=int(input())
                                mp.dps=精度
                                打字机(str(mp.e)) 
                            elif 无理数=="根":
                                打字机("输入你想要的精度(从整数算起)")
                                精度=int(input())
                                mp.dps=精度
                                打字机('输入底数')
                                底数=float(input())
                                打字机('输入根号次数')
                                根号次数=float(input())
                                if 底数>=0:
                                    根号数=mp.power(底数,1/根号次数)
                                else:
                                    根号数=底数**(1/根号次数)
                                打字机(str(根号数))    
                            else:
                                打字机("抱歉，暂时没有你想要的功能")
                        except ZeroDivisionError:
                            打字机('抱歉,0不能做根号次数')
                        except ValueError:  
                            打字机('抱歉,请输入数字')          
                    elif  询=="否" :
                        打字机("感谢你的使用")  
                        break    
            elif 计算内容=="特殊函数计算" or 计算内容=="16":
                打字机('是否开始使用(特殊函数计算功能):')
                问=input()
                while 问=="是":
                    打字机('是否继续使用(特殊函数计算功能):')
                    询=input()
                    if 询=="是":
                        打字机('选择你要计算的函数(Gamma(伽马函数),zeta(黎曼ζ函数),lambertw(兰伯特W函数),bernoulli(查看伯努利数))')
                        特殊函数=input()
                        打字机("输入你想要的精度(从整数算起)")
                        精度=int(input())
                        mp.dps=精度
                        if 特殊函数=='Gamma' or 特殊函数=="伽马函数":
                            打字机('输入伽马函数的x')
                            x=float(input())
                            伽马结果=mp.gamma(x)
                            打字机(f'你要的伽马值为{伽马结果}')
                        elif 特殊函数=="zeta" or 特殊函数=="黎曼ζ函数":
                            打字机('输入黎曼ζ函数的s')
                            s=float(input())
                            黎曼ζ结果=mp.zeta(s)
                            打字机(f'你要的黎曼ζ值为{黎曼ζ结果}')
                        elif 特殊函数=="lambertw" or 特殊函数=="兰伯特W函数":
                            打字机('兰伯特W函数方程:xe**x=y')
                            打字机('输入兰伯特W函数的y')
                            y=float(input())
                            兰伯特W结果=mp.lambertw(y)
                            打字机(f'你要的兰伯特W值为{兰伯特W结果}') 
                        elif 特殊函数=="bernoulli" or 特殊函数=="查看伯努利数":
                            打字机('输入你要查看伯努利数的位数')
                            位数=int(input())
                            伯努利数=mp.bernoulli(位数)
                            打字机(f'你要的第{位数}位的伯努利数为{伯努利数}') 
                        else:
                            打字机("抱歉，暂时没有你想要的功能")    
                    elif  询=="否" :
                        打字机("感谢你的使用")  
                        break               
            else:
                打字机("抱歉，暂时没有你想要的功能")   
        else:
            打字机("谢谢使用,,下次再见")   
            break 
    结束使用时间=datetime.now()
    所用时间=结束使用时间-开始使用时间
    打字机('工具箱使用时间为'+str(所用时间.total_seconds())+'秒')  
    
@函数日志    
def sousuo():  
    打字机('是否开始使用网络搜索工具')
    开头询问=input()
    开始使用时间=datetime.now()
    while 开头询问=="是":
        打字机('是否继续使用网络搜索工具')
        循环询问=input()
        if 循环询问!="否":
            打字机("欢迎使用网络搜索工具1.0版本")
            打字机("""
请选择你要进行的内容：
1. 百度英语翻译    2.搜狗搜索    """)
            计算内容 = input()
            if  计算内容=="百度英语翻译" or 计算内容=="1":
                y = "https://fanyi.baidu.com/sug"
                打字机('请输入一个单词：')
                z = input('')
                data = {'kw': z}
                t = requests.post(y, data=data)
                x = t.json()
                打字机(json.dumps(x, ensure_ascii=False, indent=2))
                
            elif 计算内容=="2" or 计算内容=="搜狗搜索":
                打字机('请输入你要检索的内容')
                x=input()
                y=f"https://www.sogou.com/web?query={x}"
                headers={"User-Agent":"Moilla/5.0(Macintosh; Intel Mac OS X 10_7_0) AppleWebKit/535.11 (KHTML, like Gecko) Chrome/17.0.963.56 Safari/535.11"}
                h=requests.get(y,headers=headers)
                clean_html = re.sub(r'<[^>]+>', '', h.text)
                clean_html = re.sub(r'<!--.*?-->', '', clean_html, flags=re.DOTALL)
                clean_html = re.sub(r'<script.*?>.*?</script>', '', clean_html, flags=re.DOTALL)
                clean_html = re.sub(r'<style.*?>.*?</style>', '', clean_html, flags=re.DOTALL)
                clean_html = re.sub(r'\s+', ' ', clean_html).strip() 
                print(clean_html)   
                    
            else:
                打字机("抱歉，暂时没有你想要的功能") 
        else:
            打字机("谢谢使用,,下次再见")   
            break
@函数日志
def web():
    打字机('是否开始使用数据工具')
    开头询问=input()
    开始使用时间=datetime.now()
    while 开头询问=="是":
        打字机('是否继续使用数据工具')
        循环询问=input()
        if 循环询问!="否":
            打字机("欢迎使用数据工具0.1版本")
            打字机("""
请选择你要进行的内容：
1. 虚拟数据模板生成    """) 
            计算内容 = input()
            if  计算内容=="虚拟数据模板生成 " or 计算内容=="1":  
                打字机("选择你要生成的模板")
                打字机('''
1. 模板一    2. 模板二''')
                模板接收=input()
                if 模板接收=="1" or 模板接收=="模板一":
                    fake=Faker('zh_CN')
                    name = fake.name()
                    phone = fake.phone_number()
                    address = fake.address()
                    email = fake.email()
                    date = fake.date()
                    x_打字机(f"姓名 ：{name}\n电话号码 : {phone}\n地址 : {address}\n邮箱 : {email}\n生日 : {date}")
                elif  模板接收=="2" or 模板接收=="模板二":  
                    fake=Faker('en_US')
                    name = fake.name()
                    phone = fake.phone_number()
                    address = fake.address()
                    email = fake.email()
                    date = fake.date()
                    x_打字机(f"姓名 ：{name}\n电话号码 : {phone}\n地址 : {address}\n邮箱 : {email}\n生日 : {date}")
            else:
                打字机("抱歉，暂时没有你想要的功能") 
        else:
            打字机("谢谢使用,,下次再见")   
            break        

                    
@函数日志            
def python():                                 
    打字机('是否开始用Python项目')
    开头询问=input()
    开始使用时间=datetime.now()
    while 开头询问=="是":
        打字机('是否继续使用Python项目')
        循环询问=input()
        if 循环询问!="否":
            打字机('选择你要使用的python项目')
            打字机("""
1. 中文工具箱    2.网络工具    3.数据工具""")
            终极询问=input()
            if 终极询问=='1' or 终极询问=='中文工具箱' or 终极询问=="工具箱" or 终极询问=="box":
                box()
            elif 终极询问=="0812":
                打字机('☺️☺️☺️☺️恭喜你发现了隐藏功能☺️☺️☺️☺️')
                if __name__ == '__main__':
                    打字机('是否开始游玩:')
                    问=input()
                    while 问=="是":
                        打字机('是否来一把:')
                        询=input()
                        if 询=="是": 
                            终函数()
                        elif  询=="否" :
                            打字机("感谢你的使用")  
                            break                 
            elif 终极询问=="网络搜索工具" or 终极询问=="2" :
                sousuo() 
            elif 终极询问=="数据工具" or 终极询问=="3" :  
                web()  
            else:
                打字机('抱歉,没有你想要的功能')   
        else:
            打字机("谢谢使用,,下次再见")   
            break 
             

@函数日志
def 密码输入器():
     try:
         打字机('请输入密码（一首歌）：')
         输入内容 = inputimeout(prompt="", timeout=60)
         密码 = 输入内容
         os.system('clear')  
         return 密码
     except TimeoutOccurred:
         打字机('密码输入超时！')
         return None
     
打字机("请在60秒内输入密码，只有两次机会")
重试次数 = 2
while 重试次数 > 0:
     输入密码 = 密码输入器()
     if 输入密码 == "夜的第七章": 
         python()
         break
     else:
         重试次数 -= 1
         if 重试次数 > 0:
             打字机(f'密码错误，你还剩{重试次数}次机会')
         else:
             打字机('密码错误，机会为0，程序结束')  
