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

def history(x,y,n,highlight=False):
    s=line(x-98,y,x-98+98*(n-1),y,'#98b3bc',6)
    for j in range(n):
        px=x-98+j*98
        if j==2 and highlight:
            s+=f'<circle cx="{px}" cy="{y}" r="42" fill="#ffebd3"/>'
        c=AMBER if j==2 and highlight else TEAL if j==2 else NAVY
        s+=f'<circle cx="{px}" cy="{y}" r="32" fill="{c}"/>'+label(px,y+9,'V'+str(j+1),24,'white')
    return s

def exchange(git,n):
    offline=n in (1,2)
    commands=(['git clone','git add train.py','git commit','git push','git pull'] if git else
              ['svn checkout','แก้ train.py','svn commit','svn commit','svn update'])
    desc=(['ทั้งคู่ได้ไฟล์งานและประวัติใน .git','มินแก้ไฟล์แล้วเลือกงานที่จะบันทึก','มินสร้าง V3 ในเครื่องได้ทันที','มินส่ง V3 ขึ้น GitHub พลอยยังมี V2','พลอยรับ V3 มารวมกับงานในเครื่อง'] if git else
          ['ทั้งคู่ได้ไฟล์งาน ประวัติอยู่ที่คลังกลาง','มินแก้ไฟล์แล้วกด Save ในเครื่อง','ส่งไม่สำเร็จ ยังไม่มี V3 ในคลังกลาง','มินส่งอีกครั้ง คลังกลางบันทึก V3','พลอยรับไฟล์รุ่น V3 จากคลังกลาง'])
    s=''
    for j,t in enumerate(['รับโครงการ','ออฟไลน์','ลองบันทึกรุ่น','ต่อเน็ตอีกครั้ง','พลอยอัปเดต']):
        x=149+j*289
        s+=rect(x-139,10,278,56,NAVY if j==n else '#edf4f7',12)
        s+=label(x,47,f'{j+1}  {t}',25,'white' if j==n else MUTED)
    for j,x in enumerate([216,728,1240]):
        center=j==1
        s+=label(x,113,['มิน','GitHub' if git else 'เซิร์ฟเวอร์กลาง','พลอย'][j],32)
        s+=asset('introNetwork',[0,3 if git else 2,1][j],x-103,120,206)
        has3=n>=[2 if git else 3,3,4][j]
        if center or git:
            s+=label(x,360,'ประวัติในคลัง' if center else 'ประวัติใน .git',24,MUTED)
            s+=history(x+(0 if has3 else 49),412,3 if has3 else 2,has3)
        else:
            s+=label(x,360,'สำเนาสำหรับแก้ไข',24,MUTED)
            s+=rect(x-142,380,284,62,'#e9f0f4')+label(x,421,'แก้ต่อจาก V2' if j==0 and n in (1,2) else 'train.py  ·  V'+('3' if has3 else '2'),27)
        status=('มี V3 แล้ว' if has3 else 'ยังเป็น V2')
        if not j and n==1:status='แก้ train.py แล้ว'
        if not j and n==2:status='สร้าง V3 สำเร็จ' if git else 'ยังส่งงานไม่ได้'
        if not center and not git:status='ไม่มีประวัติครบชุด' if n==0 else status
        s+=label(x,490,status,26,AMBER if n==2 and j==0 and not git else TEAL if has3 else MUTED)
    for j,x in enumerate([472,984]):
        if offline:
            s+=f'<path stroke="#bd5432" stroke-width="4" stroke-dasharray="11 10" d="M{x-139} 232 h278"/>'
            s+=rect(x-29,203,58,58,'#fff1de',29)+line(x-10,222,x+10,242,AMBER)+line(x-10,242,x+10,222,AMBER)
            s+=label(x,184,'ออฟไลน์',26,AMBER)
        elif n==0 or n==j+3:
            d=-1 if n==0 and j==0 else 1
            s+=arrow(x-136*d,x+136*d,232)
            s+=label(x,183,commands[n],29,TEAL)
            s+=label(x,291,('ไฟล์ + ประวัติ' if git else 'ไฟล์งาน V2') if n==0 else ('ส่ง V3' if git else 'ส่งการแก้ไข') if not j else 'รับ V3',24,MUTED)
            packet=('V1–V2' if git else 'V2') if n==0 else 'Δ' if n==3 and not git else 'V3'
            s+=f'<g transform="translate({x} 232)"><g class="packet {"to-left" if d<0 else "to-right"}">'+rect(-35,-21,70,42,NAVY,9)+label(0,7,packet,19,'white')+'</g></g>'
        else:
            s+=line(x-136,232,x+136,232,'#d4dfe6',4)
    s+=rect(22,510,1412,74,NAVY)
    s+=label(245,557,commands[n],30,'#ffbc82' if n==2 and not git else '#77efd6')
    s+=line(451,527,451,567,'#56718d',2)+label(937,557,desc[n],29,'white')
    return svg(s)

def demo(git):
    frames=''.join(f'<div class="net-frame" data-index-case="{n}"{"" if not n else " hidden"}>'+exchange(git,n)+'</div>' for n in range(5))
    buttons=''.join(f'<button type="button" data-net="{k}">{v}</button>' for k,v in
                   [('reset','เล่นใหม่'),('back','← ย้อน'),('play','เล่น'),('next','ถัดไป →')])
    return '<div class="scene-stage devcases network-demo">'+frames+'<div class="net-controls">'+buttons+'<span class="net-count">1 / 5</span></div></div>'

def network(mode):
    versions,focus,sub,question={
        'cloud':([3,2,2],-1,['มี V3 อยู่คนเดียว','ทีมเห็น V2 บนเว็บ','ยังใช้ V2'],'ต่ออินเทอร์เน็ตแล้ว แต่ V3 ยังอยู่ที่เครื่องมิน ใครต้องทำอะไรต่อ'),
        'push':([3,3,2],1,['ส่ง V3 แล้ว','เปิดดู V3 บนเว็บได้','ไฟล์ยังเป็น V2'],'มินส่งงานสำเร็จแล้ว ถ้าพลอยเปิดไฟล์ในเครื่องตอนนี้ จะเห็นโค้ดใหม่ไหม'),
        'pull':([3,3,3],2,['มี V3','มี V3','ไฟล์อัปเดตเป็น V3'],'ตอนนี้ทั้งคู่ใช้โค้ดรุ่นเดียวกัน พลอยรับงานต่อจาก V2 ได้โดยไม่ต้อง clone ใหม่')}[mode]
    nodes=['มิน','GitHub','พลอย']
    s=''
    for j,x in enumerate([216,728,1240]):
        s+=label(x,59,nodes[j],35,NAVY)
        s+=asset('introNetwork',[0,3,1][j],x-136,73,272)
        v=versions[j]
        if not v:
            s+=rect(x-137,363,274,66,'#e9f0f4')+label(x,407,'ไฟล์ที่กำลังแก้',27)
        else:s+=history(x,396,v,j==focus)
        s+=label(x,493,sub[j],28,AMBER if j==focus else TEAL if v==3 else MUTED)
    for i,x in enumerate([472,984]):
        if (mode=='push' and i==0) or (mode=='pull' and i==1):
            s+=arrow(x-112,x+112,238,TEAL)+label(x,191,'git push' if i==0 else 'git pull',34,TEAL)
            s+=label(x,286,'ส่งขึ้นเว็บ' if i==0 else 'รับมารวม',25,TEAL)
        else:s+=line(x-110,238,x+110,238,'#c5d5dc',4)
    return s+rect(35,544,1386,82,NAVY)+label(728,596,question,29,'white')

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
    for git,key,title,caption in [
      (False,'central','Centralized VCS  ·  SVN เก็บประวัติไว้ที่เซิร์ฟเวอร์กลาง',
       'SVN 1.0 เปิดตัวในปี 2004 • เครื่องของแต่ละคนมีไฟล์งานและข้อมูลฐานสำหรับเทียบการแก้ไข แต่ต้องติดต่อคลังกลางเพื่อบันทึกรุ่นใหม่'),
      (True,'dist','Distributed VCS  ·  Git เก็บประวัติไว้ในเครื่องของแต่ละคน',
       'Git เป็นระบบกระจายตั้งแต่ปี 2005 • เมื่อ clone แบบเต็ม แต่ละคนได้โฟลเดอร์ซ่อน .git ที่เก็บประวัติ ส่วน GitHub เป็นที่แลกเปลี่ยนงานของทีม')]:
        result.append(content('I'+key,group,'พื้นฐาน Git',group,title,demo(git),caption,
            no_zoom=True,images=['git-network-intro.png'],l_ref='Intro'))
    for k,title,cap in [
      ('cloud','ย้อนดูช่วงก่อน push  ·  ใครมี V3 อยู่ในเครื่องบ้าง','Git ใช้จัดการรุ่นในเครื่อง (local) ส่วน GitHub เป็นบริการที่ทีมใช้เก็บสำเนาร่วมกันบนเว็บ (remote)'),
      ('push','git push  ·  มินส่ง V3 จากเครื่องขึ้น GitHub','สังเกตจุด V3 ที่เพิ่มขึ้นตรงกลาง หลัง push เพื่อนที่มีสิทธิ์เปิดดูโค้ดใหม่บนเว็บได้ทันที'),
      ('pull','git pull  ·  พลอยรับ V3 จาก GitHub มารวมกับงานในเครื่อง','ครั้งแรกใช้ clone เพื่อรับสำเนา จากนั้นจึงใช้ pull เพื่อรับและรวมงานใหม่ • ตัวอย่างนี้พลอยยังไม่ได้แก้โค้ดแยกจากมิน')]:
        frame(k,title,cap,network(k))
    group='01 · เตรียมลงมือทำ LAB'
    reuse(80)
    for k in ['git_01','w02_three_problems','w02_div_basics','git_05','git_06','git_07']:
        reg.used_keys.discard(k)
    return result
