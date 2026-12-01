#!/usr/bin/env python3
"""Build original editorial layout illustrations; not GitHub-rendered screenshots.

Development-only dependency: Pillow. Supply a CJK font with --font if the default
system candidates are absent. Fonts are not bundled or redistributed.
"""
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
BG, INK, MUTED, LINE = "#f3f2ed", "#202624", "#626c67", "#dce1dc"
GREEN, BLUE, ORANGE = "#24745b", "#255fa3", "#b96529"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--font", type=Path)
    args = parser.parse_args()
    candidates = [args.font] if args.font else [
        Path('/System/Library/Fonts/STHeiti Light.ttc'),
        Path('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'),
        Path('C:/Windows/Fonts/msyh.ttc'),
    ]
    font_path = next((p for p in candidates if p and p.exists()), None)
    if not font_path:
        parser.error("Pass --font with a locally licensed CJK font path")
    out = ROOT / "docs/assets"
    out.mkdir(parents=True, exist_ok=True)
    fonts = {}

    def font(size):
        if size not in fonts:
            fonts[size] = ImageFont.truetype(str(font_path), size)
        return fonts[size]

    def text(draw, xy, value, size=22, fill=INK):
        draw.text(xy, value, font=font(size), fill=fill)

    def lines(draw, x, y, widths, color=LINE, gap=12, thick=4):
        for width in widths:
            draw.rounded_rectangle((x, y, x + width, y + thick), radius=2, fill=color)
            y += gap

    def box(draw, xy, fill, outline=None, radius=10):
        draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=1)

    def mini(draw, x, y, w, h, kind):
        # Each miniature shows a different content order rather than a new color.
        box(draw, (x, y, x+w, y+h), "#ffffff", LINE, 8)
        x, y, w = x+18, y+18, w-36
        if kind == 0:  # product
            text(draw, (x,y), "A useful little tool", 16)
            lines(draw,x,y+30,[w*.85,w*.55],gap=9,thick=3)
            box(draw,(x,y+61,x+w,y+134),"#dcece5")
            text(draw,(x+12,y+82),"REAL PRODUCT VIEW",13,GREEN)
            lines(draw,x,y+150,[w*.7,w*.94],gap=10,thick=3)
        elif kind == 1:  # terminal
            text(draw,(x,y),"One command. One result.",15)
            box(draw,(x,y+34,x+w,y+134),"#202a33")
            text(draw,(x+12,y+47),"$ tool input --preview",13,"#b5e6ce")
            text(draw,(x+12,y+76),"3 files ready",13,"#e8eeee")
            text(draw,(x+12,y+103),"0 files changed",13,"#e8eeee")
            lines(draw,x,y+152,[w*.4,w*.85],gap=10,thick=3)
        elif kind == 2:  # library
            text(draw,(x,y),"Start with a working call",15)
            box(draw,(x,y+34,x+w,y+108),"#edf3fa")
            text(draw,(x+12,y+48),"import { parse } from 'tool'",12,BLUE)
            text(draw,(x+12,y+74),"const result = parse(input)",12,BLUE)
            text(draw,(x,y+127),"Install  /  API  /  Compatibility",12)
            lines(draw,x,y+156,[w*.93],thick=3)
        elif kind == 3:  # before / after
            text(draw,(x,y),"Same input. Visible change.",15)
            half=(w-10)/2
            box(draw,(x,y+34,x+half,y+132),"#f3e9df")
            box(draw,(x+half+10,y+34,x+w,y+132),"#dfede5")
            text(draw,(x+10,y+45),"BEFORE",11,ORANGE)
            text(draw,(x+half+20,y+45),"AFTER",11,GREEN)
            lines(draw,x+10,y+80,[half*.7,half*.5,half*.75],gap=12,thick=4)
            lines(draw,x+half+20,y+80,[half*.7]*3,gap=12,thick=4)
            text(draw,(x,y+149),"Conditions + reproduction",12)
        elif kind == 4:  # workflow
            text(draw,(x,y),"Give this → Get that",16)
            box(draw,(x,y+34,x+w,y+80),"#edf3fa")
            text(draw,(x+12,y+45),"INPUT / one clear request",12,BLUE)
            box(draw,(x,y+91,x+w,y+137),"#dfede5")
            text(draw,(x+12,y+103),"OUTPUT / useful deliverables",12,GREEN)
            text(draw,(x,y+155),"Read → Choose → Create → Check",11)
        elif kind == 5:  # gallery
            text(draw,(x,y),"Browse useful work",16)
            cw=(w-12)/3
            for a in range(3):
                box(draw,(x+a*(cw+6),y+35,x+a*(cw+6)+cw,y+111),["#dae9e2","#e4eaf4","#f1e4d6"][a])
                draw.ellipse((x+a*(cw+6)+15,y+50,x+a*(cw+6)+cw-15,y+94),fill=[GREEN,BLUE,ORANGE][a])
            text(draw,(x,y+130),"Pick a category → Use the asset",12)
            lines(draw,x,y+155,[w*.7],thick=3)
        elif kind == 6:  # local first
            text(draw,(x,y),"Your files, on your device",15)
            box(draw,(x,y+36,x+w,y+95),"#e5efe9")
            text(draw,(x+12,y+55),"Device → Local files → Export",12,GREEN)
            text(draw,(x,y+114),"Start locally",14)
            text(draw,(x,y+142),"Backup / Restore / Network",12)
        elif kind == 7:  # research
            text(draw,(x,y),"Question → Evidence",16)
            text(draw,(x,y+31),"STATUS / experimental",11,ORANGE)
            for a,v in enumerate([.45,.65,.82]):
                box(draw,(x,y+57+a*25,x+w*v,y+69+a*25),["#bdd3ca","#78aa94",GREEN][a],radius=3)
            text(draw,(x,y+143),"Method / Reproduce / Limits",12)
        elif kind == 8:  # collection
            text(draw,(x,y),"Find the right resource",16)
            for a,label in enumerate(["01  Capture & collect","02  Make & transform","03  Share & publish"]):
                text(draw,(x,y+39+a*39),label,13)
                lines(draw,x,y+64+a*39,[w*.9],thick=2)
        elif kind == 9:  # platform
            text(draw,(x,y),"Choose your entry point",15)
            box(draw,(x+w*.3,y+35,x+w*.7,y+74),"#e7edf4")
            text(draw,(x+w*.36,y+44),"CORE",12,BLUE)
            draw.line((x+w*.5,y+75,x+w*.5,y+94),fill=MUTED,width=2)
            draw.line((x+30,y+94,x+w-30,y+94),fill=MUTED,width=2)
            for a,label in enumerate(["CLI","SDK","APP"]):
                xx=x+a*w/3
                box(draw,(xx,y+100,xx+w/3-6,y+136),"#edf1ee")
                text(draw,(xx+16,y+109),label,11)
            text(draw,(x,y+153),"Run one complete path",12)
        elif kind == 10:  # minimal
            text(draw,(x,y),"One small job, done.",18)
            lines(draw,x,y+38,[w*.9,w*.68],gap=11,thick=3)
            box(draw,(x,y+75,x+w,y+112),"#f1f3f2")
            text(draw,(x+10,y+85),"$ one useful invocation",12)
            text(draw,(x,y+140),"Start · Limits · Help",12)
        else:  # story
            text(draw,(x,y),"Why I made this",17)
            draw.rectangle((x,y+35,x+3,y+83),fill=ORANGE)
            text(draw,(x+14,y+35),"One everyday problem.",13)
            text(draw,(x+14,y+58),"A small, concrete solution.",12)
            box(draw,(x,y+99,x+80,y+161),"#f1e4d6")
            text(draw,(x+96,y+107),"Try the task",13)
            text(draw,(x+96,y+135),"Know the tradeoffs",11)

    names=[("产品展示","先看效果，再开始使用"),("命令行","输入与输出直接可见"),("开发库","最小调用，随后集成"),("前后对照","同一输入，比较变化"),("工作流","从请求到具体交付"),("作品集","先浏览，再选取素材"),("本地工具","数据去向与恢复方式"),("研究实验","结果、条件与复现"),("资源集合","按任务找到合适入口"),("多模块平台","找到组件，跑通链路"),("极简工具","一句用途，一次调用"),("创作故事","从困扰讲到产品取舍")]
    im=Image.new("RGB",(1680,1400),BG); d=ImageDraw.Draw(im)
    text(d,(70,48),"GitHub Showcase",40)
    text(d,(70,106),"12 种阅读路径，让不同项目被理解",26)
    text(d,(70,152),"结构示意 · 可用 Markdown 模板 · 视觉与语言可分别选择",17,MUTED)
    for i,(name,desc) in enumerate(names):
        x=70+(i%4)*392; y=220+(i//4)*360
        text(d,(x,y),f"{i+1:02}  {name}",22)
        text(d,(x,y+37),desc,16,MUTED)
        mini(d,x,y+80,364,235,i)
    text(d,(70,1333),"原创版式示意，非 GitHub 实际截图。选结构是为了改变阅读路径，不只是更换颜色。",17,MUTED)
    im.save(out/"template-gallery.png",optimize=True)

    im=Image.new("RGB",(1920,1280),BG); d=ImageDraw.Draw(im)
    text(d,(66,40),"同一个项目，三种介绍方式",38)
    text(d,(66,98),"内容都来自 GitHub Showcase；改变的是首屏重点与阅读顺序。",21,MUTED)
    modes=[("01 / 产品展示","看见能得到什么",GREEN),("02 / 工作流","看清输入与交付",BLUE),("03 / 极简","直接开始一个任务",ORANGE)]
    for i,(label,desc,color) in enumerate(modes):
        x=66+i*610
        text(d,(x,161),label,25,color)
        text(d,(x,204),desc,19,MUTED)
        box(d,(x,250,x+568,1176),"#ffffff",LINE,12)
        text(d,(x+28,278),"README.md",15,MUTED)
        d.line((x+28,316,x+540,316),fill=LINE,width=1)
        text(d,(x+28,345),"GitHub Showcase",31)
        if i==0:
            text(d,(x+28,405),"让做好的工具，被看懂、被用起来。",20)
            text(d,(x+28,451),"浏览模板  ·  开始使用",18,BLUE)
            box(d,(x+28,506,x+540,751),"#e4eee8")
            text(d,(x+52,530),"12 种结构 / 不同的阅读路径",22,GREEN)
            for j,(a,b) in enumerate([("产品展示","真实效果在前"),("命令行","命令与输出"),("工作流","输入和交付")]):
                yy=582+j*44
                text(d,(x+52,yy),a,18)
                text(d,(x+205,yy),b,17,MUTED)
            text(d,(x+28,797),"你的项目可以这样介绍",24)
            for j,a in enumerate(["• 先展示一个真实任务的效果","• 再给最短的开始方式","• 讲清当前限制与帮助入口"]):
                text(d,(x+28,849+j*41),a,18)
            text(d,(x+28,1004),"开始使用",24)
            text(d,(x+28,1054),"让 Codex 读取 Skill 与当前项目。",18)
            text(d,(x+28,1101),"本地 v0.1.0 · 尚未公开发布",16,MUTED)
        elif i==1:
            text(d,(x+28,405),"从一句请求，到一套可审阅材料。",20)
            text(d,(x+28,472),"交给它",24)
            box(d,(x+28,517,x+540,663),"#edf3fa")
            for j,a in enumerate(["这个工具准备开源。", "请读代码和截图，制作中英文介绍。", "先放效果，再写最短开始方式。"]):
                text(d,(x+48,537+j*36),a,18)
            text(d,(x+28,704),"拿回来",24)
            for j,(a,b) in enumerate([("README","定位、用途、开始方式"),("图文安排","已有素材与缺少的图"),("检查记录","已核对与待验证内容")]):
                yy=757+j*64
                text(d,(x+28,yy),a,19,color)
                text(d,(x+164,yy),b,17)
                d.line((x+28,yy+42,x+540,yy+42),fill=LINE)
            text(d,(x+28,986),"读取 → 选型 → 创作 → 检查",21)
            text(d,(x+28,1054),"依赖、费用与发布权限单独说明。",18)
            text(d,(x+28,1101),"本地 v0.1.0 · 尚未公开发布",16,MUTED)
        else:
            for j,a in enumerate(["按项目特点选择模板，", "写清它是什么、能做什么、怎样开始。"]):
                text(d,(x+28,405+j*34),a,19)
            box(d,(x+28,509,x+540,668),"#f3f5f4")
            for j,a in enumerate(["请读取 SKILL.md，", "为当前项目制作 README 草稿。", "核对真实功能，列出待验证的地方。"]):
                text(d,(x+48,532+j*36),a,17)
            text(d,(x+28,717),"开始",24)
            text(d,(x+28,765),"在仓库里打开 Codex，发送请求。",18)
            text(d,(x+28,810),"查看 12 种模板 →",18,BLUE)
            text(d,(x+28,890),"使用前知道",24)
            for j,a in enumerate(["不自带模型，无必需付费 API。", "静态检查不能代替真实功能验证。", "本地首版，真实工具试用待完成。"]):
                text(d,(x+28,938+j*36),a,17,MUTED)
            text(d,(x+28,1101),"贡献说明  ·  MIT License",16,MUTED)
    text(d,(66,1220),"版式示意，非 GitHub 实际截图。完整可编辑版本位于 examples/。",18,MUTED)
    im.save(out/"three-directions.png",optimize=True)
    print("Created 2 original layout illustrations in docs/assets/")


if __name__ == "__main__":
    main()
