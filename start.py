
import jmcomic
import os

jmnum = input("请输入要下载的JM车号：")

# 自定义文件名（PDF用）
from jmcomic import JmModuleConfig
# 你需要写一个函数，把字段名作为key，函数作为value，加到JmModuleConfig.AFIELD_ADVICE这个字典中
JmModuleConfig.AFIELD_ADVICE['myname'] = lambda album: f'【{album.id}】 {album.title}'

# 读取下载配置文件
option = jmcomic.create_option_by_file('./option.yml')

# 使用option对象来下载本子
option.download_album(jmnum)

# 进程结束后保留命令行窗口
os.system("pause")