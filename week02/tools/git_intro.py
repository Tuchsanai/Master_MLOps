"""Intro diagrams, with stable positions across before/after frames."""
from html import escape

NAVY='#112948'
TEAL='#00786e'
AMBER='#a74912'
MUTED='#48637b'
LIGHT='#d2f4ec'
PAPER='#ffffff'

def label(x,y,t,size=30,color=NAVY,bold=True,anchor='middle'):
    return f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" font-size="{size}" font-weight="{700 if bold else 400}">{escape(t)}</text>'

def rect(x,y,w,h,c,r=16):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>'

def line(x,y,x2,y2,c=TEAL,width=5):
    return f'<path d="M{x},{y} L{x2},{y2}" stroke="{c}" stroke-width="{width}" stroke-linecap="round"/>'

def arrow(x,x2,y,c=TEAL):
    dx=18 if x2>x else -18
    return line(x,y,x2,y,c)+line(x2-dx,y-13,x2,y,c)+line(x2-dx,y+13,x2,y,c)

def asset(key,i,x,y,size):
    return (f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="{500*(i%2)} {500*(i//2)} 500 500" overflow="hidden">'
            f'<image data-asset="{key}" width="1000" height="1000" preserveAspectRatio="none"/></svg>')

def timeline():
    points=[
        ('1991','Linux','นักพัฒนาจากหลายที่','ช่วยกันพัฒนา Linux'),
        ('2002','BitKeeper','ทีม Linux เริ่มใช้เครื่องมือ','ที่ให้แต่ละคนเก็บประวัติได้'),
        ('2005','Git','เมื่อใช้ BitKeeper ฟรีต่อไม่ได้','Linus Torvalds จึงเริ่มสร้าง Git'),
        ('2008','GitHub','ทีมต่าง ๆ เริ่มฝากโค้ด Git','และทำงานร่วมกันบนเว็บ')]
    s=line(192,285,1264,285,'#aec7c8',5)
    for i,(year,tool,a,b) in enumerate(points):
        x=191+i*358
        c=TEAL if i==2 else NAVY
        s+=asset('introHistory',i,x-124,6,248)
        s+=f'<circle cx="{x}" cy="285" r="18" fill="{c}"/>'
        s+=label(x,356,year,42,c)+label(x,405,tool,32,c)
        s+=label(x,462,a,24,NAVY,False)+label(x,500,b,24,NAVY,False)
    return s+rect(35,545,1386,80,NAVY)+label(728,596,'Git เกิดขึ้นเพื่อให้ทีมใหญ่แก้โค้ดหลายส่วนพร้อมกันและรวมงานได้รวดเร็ว',30,'white')

def divider():
    return ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1600" height="900" viewBox="0 0 1600 900" font-family="Leelawadee UI, Tahoma, sans-serif">'
       '<image width="1600" height="900" data-asset="introDivider" preserveAspectRatio="xMidYMid slice"/>'
       +line(102,220,193,220,'#67e6d6',6)
       +label(103,286,'จากปัญหาของสองคน สู่การทำงานของทีมใหญ่',30,'#8ef0dc',True,'start')
       +label(98,421,'จุดกำเนิดของ Git',82,'white',True,'start')
       +label(102,530,'ถ้าคนหลายร้อยคนแก้โค้ดพร้อมกัน',38,'#e3ebfa',False,'start')
       +label(102,590,'ทีมจะเก็บประวัติและรวมงานอย่างไร',38,'#e3ebfa',False,'start')
       +'</svg>')


def svg(body):
    return '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1456 648" width="1456" height="648" font-family="Leelawadee UI, Tahoma, sans-serif">'+rect(0,0,1456,648,PAPER)+body+'</svg>'

def intro(slides,reg,content):
    group='01 · จากปัญหาไฟล์หลายรุ่นสู่ Git และ GitHub'
    result=[]
    for key,name in [('introHistory','history'),('introNetwork','network'),('introDivider','divider')]:
        reg.register(key,'git-'+name+'-intro.png',max_width=1800,is_ai=True)
        reg.mark_used(key)
    def reuse(n,title=None,caption=None):
        s=slides[n-1]
        s['group']=group
        if title:
            s.update(title=title,title_plain=title,caption=caption,kicker=group,badge='จุดเริ่มต้น')
        result.append(s)
    def frame(key,title,caption,body):
        result.append(content('I'+key,group,'พื้นฐาน Git',group,title,
            '<div class="scene-stage">'+svg(body)+'</div>',caption,
            images=['git-history-intro.png' if key=='history' else 'git-network-intro.png'],l_ref='Intro'))
    reuse(1)
    from dev_cases import opening
    result.extend(opening(reg,content,group))
    group='01 · จุดกำเนิดของ Git และการทำงานร่วมกัน'
    frame('history','จากทีม Linux สู่ Git และ GitHub','Git เป็นเครื่องมือเก็บประวัติที่เกิดขึ้นในปี 2005 ส่วน GitHub เป็นบริการที่เปิดตัวในอีกสามปีต่อมา',timeline())
    import team_sim
    result.append(content('Ihash',group,'พื้นฐาน Git',group,'Git ระบุแต่ละรุ่นด้วยรหัส commit ที่เรียกว่า hash',
        '<div class="scene-stage">'+team_sim.primer()+'</div>',
        'Git เก็บประวัติในโฟลเดอร์ .git ของเครื่องเรา • เมื่อเพื่อนรับ commit เดียวกันไป รหัสจะยังเหมือนเดิม',
        no_zoom=True,images=['git-network-intro.png'],l_ref='Intro'))
    result.append(content('Idist',group,'พื้นฐาน Git',group,'Distributed Git  ·  ตามรอย train.py ในทีม 3 คน',
        team_sim.demo(),'กด → ทีละขั้น หรือเล่นอัตโนมัติจนถึงจุดที่ต้องเลือก • สีเข้มคือรุ่นที่ใช้อยู่ในแต่ละที่ • V1–V6 เป็นชื่อสมมติ รหัสข้าง ๆ มาจาก Git จริง',
        no_zoom=True,images=[],l_ref='Intro'))
    group='01 · เตรียมลงมือทำ LAB'
    reuse(80)
    for k in ['git_01','w02_three_problems','w02_div_basics','git_05','git_06','git_07']:
        reg.used_keys.discard(k)
    return result
