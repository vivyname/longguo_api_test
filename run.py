import pytest
import os
from pathlib import Path

# 定义 Allure 临时结果目录（放在 tmp 下）
allure_results_dir = "./tmp/allure-results"
# 确保目录存在
Path(allure_results_dir).mkdir(parents=True, exist_ok=True)

if __name__ == '__main__':
    # 运行 pytest，指定测试用例目录和 Allure 结果目录
    pytest.main([
        "./case",  # 测试用例所在目录
        "--alluredir", allure_results_dir,  # 指定 Allure 结果输出到 tmp 下的目录
        "-v"  # 显示详细日志
    ])

    # 生成 Allure 报告（需要 Allure 命令行工具，也可手动执行 allure generate 命令）
    # 这里通过 os.system 调用命令行生成报告，生成到 ./tmp/allure-report 目录
    os.system(f"allure generate {allure_results_dir} -o ./tmp/allure-report --clean")
    # 可选：打开报告（如果需要自动在浏览器打开）
    os.system(f"allure open ./tmp/allure-report")