"""สไลด์หน้า 1–19: เปิดเรื่อง (1–6) · ตั้งค่า git config (7–12) · ป้าย branch (13–19)."""
from assets_loader import canonical_cmd, esc
from scene_common import (
    GRID_CX,
    GRID_NODE_CY,
    GRID_NODE_H,
    GRID_NODE_TOP,
    GRID_NODE_W,
    content_slide,
    dark_slide,
    guess_box_html,
    mini_term_html,
    render_commit_nodes_and_links,
    render_stage_badges,
)


def build_intro_and_config_slides(reg):
    slides = []
    g_intro = "1 · เปิดเรื่องและโจทย์จากพี่เลี้ยง"
    g_cfg = "2 · ตั้งค่าตัวตนและการดึงงาน (git config)"
    g_br = "3 · ป้าย branch แยกการทดลอง"

    # ------------------------------------------------------------------ 1. Cover
    slides.append(dark_slide(
        reg, g_intro, "ปกบทเรียน", "w03_cover",
        "06048208 MLOps · สัปดาห์ที่ 3",
        "<code>branch</code>, <code>merge</code>, <code>config</code><br>และ Pull Request ในงาน ML",
        "ทดลองปรับโมเดลคัดแยกคำร้องเร่งด่วนบนกิ่งแยก รวมงานทีมสองคน และตรวจโค้ดก่อนรับเข้า <code>main</code>",
        chips=[
            ("13 ธันวาคม 2026", ""),
            ("repo: complaint-urgency", "teal"),
            ("git 2.56.1 · Python 3.12.3 · scikit-learn 1.9.1", "amber"),
        ],
        is_ai=True,
    ))

    # ------------------------------------------------------------------ 2. Roadmap (Single continuous journey path)
    st2 = f"""
    <div class="scene-stage" data-scene="intro-roadmap">
      <div class="zone-wash wash-navy" style="left:18px;top:18px;width:1420px;height:574px"></div>
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <line x1="120" y1="292" x2="1320" y2="292" stroke="#cbd5e1" stroke-width="10" stroke-linecap="round"/>
        <line x1="120" y1="292" x2="410" y2="292" stroke="#12305e" stroke-width="6" stroke-linecap="round"/>
        <line x1="410" y1="292" x2="720" y2="292" stroke="#0f8f8c" stroke-width="6" stroke-linecap="round"/>
        <line x1="720" y1="292" x2="1030" y2="292" stroke="#6d4bb3" stroke-width="6" stroke-linecap="round"/>
        <line x1="1030" y1="292" x2="1320" y2="292" stroke="#e87f1c" stroke-width="6" stroke-linecap="round"/>
        <polygon points="1340,292 1318,280 1318,304" fill="#15803d"/>
        <circle cx="150" cy="292" r="14" fill="#12305e"/>
        <circle cx="430" cy="292" r="14" fill="#0f8f8c"/>
        <circle cx="728" cy="292" r="14" fill="#6d4bb3"/>
        <circle cx="1026" cy="292" r="14" fill="#e87f1c"/>
        <circle cx="1312" cy="292" r="16" fill="#15803d"/>
        <!-- เส้นโยงลงช่วง LAB 3 ช่วง -->
        <path d="M 150,310 C 150,404 250,432 340,432" fill="none" stroke="#0f8f8c" stroke-width="4" stroke-dasharray="6 4"/>
        <path d="M 430,310 L 430,432" fill="none" stroke="#0f8f8c" stroke-width="4" stroke-dasharray="6 4"/>
        <path d="M 728,310 L 728,432" fill="none" stroke="#6d4bb3" stroke-width="4" stroke-dasharray="6 4"/>
        <path d="M 1026,310 L 1026,432" fill="none" stroke="#e87f1c" stroke-width="4" stroke-dasharray="6 4"/>
      </svg>

      <!-- จุด 1: ตั้งค่า -->
      <div style="position:absolute;left:36px;top:36px;width:232px;z-index:8;text-align:center;display:flex;flex-direction:column;align-items:center;gap:4px">
        <div class="sp sp-gear-config" style="width:86px;height:86px"></div>
        <div class="vc-title">1 · ตั้งค่า</div>
        <div class="vc-body"><code>git config</code> · <code>pull.rebase</code></div>
      </div>

      <!-- จุด 2: แยกกิ่ง -->
      <div style="position:absolute;left:312px;top:36px;width:240px;z-index:8;text-align:center;display:flex;flex-direction:column;align-items:center;gap:4px">
        <div class="sp sp-branch-tag" style="width:86px;height:86px"></div>
        <div class="vc-title" style="color:var(--teal-dark)">2 · แยกกิ่ง</div>
        <div class="vc-body"><code>branch</code> · <code>HEAD</code> · <code>switch</code></div>
      </div>

      <!-- จุด 3: รวมงาน -->
      <div style="position:absolute;left:604px;top:36px;width:250px;z-index:8;text-align:center;display:flex;flex-direction:column;align-items:center;gap:4px">
        <div class="sp sp-merge-join" style="width:86px;height:86px"></div>
        <div class="vc-title" style="color:var(--purple)">3 · รวมงาน</div>
        <div class="vc-body">FF · 3-way · แก้ Conflict</div>
      </div>

      <!-- จุด 4: ตรวจ PR -->
      <div style="position:absolute;left:898px;top:36px;width:258px;z-index:8;text-align:center;display:flex;flex-direction:column;align-items:center;gap:4px">
        <div class="sp sp-magnifier-review" style="width:86px;height:86px"></div>
        <div class="vc-title" style="color:#9a3412">4 · ตรวจ PR</div>
        <div class="vc-body">Remote · Leakage · Trade-off</div>
      </div>

      <!-- จุด 5: ตอบพี่เลี้ยง -->
      <div style="position:absolute;left:1202px;top:36px;width:220px;z-index:8;text-align:center;display:flex;flex-direction:column;align-items:center;gap:4px">
        <div class="sp sp-shield-check" style="width:86px;height:86px"></div>
        <div class="vc-title" style="color:#14532d">ตอบพี่เลี้ยง</div>
        <div class="vc-body"><code>0.854 / 0.843</code></div>
      </div>

      <!-- แถบลงมือทำจริง 3 LAB บนเส้นทางเดียว -->
      <div style="position:absolute;left:56px;top:434px;width:1344px;z-index:8;display:flex;align-items:center;justify-content:space-between;gap:20px;background:#ffffff;border:2px solid #cbd5e1;border-radius:16px;padding:14px 28px;box-shadow:0 6px 18px rgba(18,48,94,0.08)">
        <div style="display:flex;align-items:center;gap:12px">
          <div class="sp sp-laptop" style="width:68px;height:68px;flex:none"></div>
          <div class="vc-body"><b style="color:var(--teal-dark)">LAB 1</b><br>Scaling + Fast-forward</div>
        </div>
        <div style="font-size:28px;font-weight:700;color:#94a3b8">→</div>
        <div class="vc-body"><b style="color:var(--purple)">LAB 2</b><br>Recall + Nida + 3-way &amp; Conflict</div>
        <div style="font-size:28px;font-weight:700;color:#94a3b8">→</div>
        <div class="vc-body"><b style="color:#9a3412">LAB 3</b><br>Pull Request ดักจับ Leakage</div>
      </div>
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_intro, "เส้นทางบทเรียน", "ภาพรวม Week 03 · ทฤษฎีอยู่ต้น ปฏิบัติอยู่ท้าย",
        "เรียนกลไก Git ทีละจังหวะ แล้วลงมือทำจริง 3 LAB บนโปรเจกต์ <code>complaint-urgency</code>",
        st2,
        "เริ่มจากสถานะจบ Week 02 (5 commit · <code>accuracy = 0.880</code>) จนถึงรุ่นที่ทีมตรวจรับผ่าน Pull Request",
        has_ai=True,
    ))

    # ------------------------------------------------------------------ 3. Story Divider
    slides.append(dark_slide(
        reg, g_intro, "คั่นตอน · โจทย์พี่เลี้ยง", "w03_story_missed",
        "สถานการณ์เปิดเรื่อง · ร้านค้าออนไลน์",
        "รุ่น <code>accuracy = 0.880</code><br>พลาดคำร้องเร่งด่วนไปกี่เรื่อง?",
        "คำร้องด่วนของลูกค้าหลุดออกจากสายพานการคัดแยก — เราจะทดลองปรับโมเดลอย่างไรโดยไม่ทำให้ <code>main</code> พัง",
        chips=[("คำถามจากพี่เลี้ยง", "amber"), ("ข้อมูลไม่สมดุล", "teal"), ("ทีมสองคน", "")],
        kicker_tone="amber",
        is_ai=True,
    ))

    # ------------------------------------------------------------------ 4. Mentor Story [EXPORT: w03-O-04.png] (Visual-first 80 urgent bar)
    st4 = f"""
    <div class="scene-stage" data-scene="intro-story">
      <div class="zone-wash wash-amber" style="left:18px;top:18px;width:1420px;height:574px"></div>
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <path d="M 412,240 L 474,240" fill="none" stroke="#e87f1c" stroke-width="5"/>
        <polygon points="484,240 470,232 470,248" fill="#e87f1c"/>
      </svg>

      <!-- ซ้าย: พี่เลี้ยงกับ 3 คำถาม -->
      <div style="position:absolute;left:36px;top:36px;width:374px;z-index:8;display:flex;flex-direction:column;align-items:center;gap:12px">
        <div class="sp sp-person-mentor" style="width:152px;height:152px"></div>
        <div style="font-size:22px;font-weight:700;color:var(--navy);line-height:1.6">พี่เลี้ยงทีม ML ถาม 3 ข้อ</div>
        <div style="width:100%;background:#ffffff;border:2.5px solid #e87f1c;border-radius:16px;padding:14px 18px;font-size:20px;font-weight:700;color:#7c2d12;line-height:1.65;box-shadow:0 6px 16px rgba(217,119,6,0.12)">
          1. พลาดคำร้องด่วนกี่เรื่อง?<br>
          2. ลดได้โดย <code>main</code> ไม่พังไหม?<br>
          3. ใครตรวจผลก่อนรับเข้าทีม?
        </div>
      </div>

      <!-- ขวา: ภาพแถบ 80 คำร้องเร่งด่วนจริง (จับได้ 51 vs พลาด 29) -->
      <div style="position:absolute;left:492px;top:40px;width:922px;z-index:8;display:flex;flex-direction:column;gap:22px">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:16px">
          <div style="display:flex;align-items:center;gap:12px">
            <div class="sp sp-envelope" style="width:62px;height:54px;flex:none"></div>
            <div>
              <div class="vc-title">รุ่น Week 02 บนชุดทดสอบ 400 เรื่อง (คำร้องด่วนจริง 80 เรื่อง)</div>
              <div class="vc-body" style="color:var(--muted)">ยังมีคำเตือน <code>ConvergenceWarning</code> ตอนเทรนโมเดล</div>
            </div>
          </div>
          <div style="display:flex;gap:12px;flex:none">
            <span style="font-family:var(--mono);font-size:24px;font-weight:700;color:var(--navy);background:#e9eff8;border:2px solid var(--navy);border-radius:12px;padding:6px 16px;line-height:1.6">acc 0.880</span>
            <span style="font-family:var(--mono);font-size:24px;font-weight:700;color:#c92a2a;background:#fdecec;border:2px solid #c92a2a;border-radius:12px;padding:6px 16px;line-height:1.6">recall 0.637</span>
          </div>
        </div>

        <!-- แถบสัดส่วนคำร้องด่วน 80 เรื่องแบบเห็นภาพทันที -->
        <div style="background:#ffffff;border:2.5px solid #cbd5e1;border-radius:18px;padding:22px 26px;box-shadow:0 8px 20px rgba(18,48,94,0.08)">
          <div style="display:flex;justify-content:space-between;font-size:20px;font-weight:700;margin-bottom:10px;line-height:1.6">
            <span style="color:var(--teal-dark)">✓ จับได้ทัน: 51 เรื่อง (63.7%)</span>
            <span style="color:#c92a2a">✗ หลุดพลาด: 29 เรื่อง (36.3%)</span>
          </div>
          <div style="width:100%;height:78px;border-radius:14px;overflow:hidden;display:flex;border:2.5px solid var(--navy)">
            <div style="width:63.75%;background:linear-gradient(90deg,#0f8f8c,#14b8a6);display:flex;align-items:center;justify-content:center;color:#ffffff;font-family:var(--mono);font-size:30px;font-weight:700;line-height:1.62">
              51 / 80
            </div>
            <div style="width:36.25%;background:linear-gradient(90deg,#dc2626,#b91c1c);display:flex;align-items:center;justify-content:center;color:#fde68a;font-family:var(--mono);font-size:30px;font-weight:700;line-height:1.62">
              พลาด 29!
            </div>
          </div>
          <div style="margin-top:14px;display:flex;align-items:center;gap:14px">
            <div class="sp sp-bell-alert" style="width:52px;height:52px;flex:none"></div>
            <div class="vc-body" style="color:#7f1d1d">
              <b>กว่า 1 ใน 3 ของคำร้องเร่งด่วนหลุดออกจากคิว</b> — แม้ <code>accuracy = 0.880</code> จะดูสูง
            </div>
          </div>
        </div>

        <div style="background:#102342;border:2px solid #5eead4;border-radius:14px;padding:14px 22px;color:#f1f5f9;font-size:21px;font-weight:600;line-height:1.62">
          <b style="color:#5eead4">เป้าหมาย Week 03:</b> แยกการทดลองบน <code>branch</code> แก้ปัญหาอย่างเป็นระบบ และส่งตรวจผ่าน Pull Request ก่อนรับเข้า <code>main</code>
        </div>
      </div>
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_intro, "โจทย์พี่เลี้ยง", "เปิดเรื่อง · รุ่น 0.880 กับคำร้องที่ตกหล่น",
        "รุ่น Week 02 ได้ <code>accuracy = 0.880</code> แต่ <code>recall = 0.637</code> — พลาดคำร้องเร่งด่วน 29 จาก 80 เรื่อง",
        st4,
        "ตัวเลขจากการรันจริงบนชุดทดสอบ 400 เรื่องของ Week 02 (คำร้องด่วน 80 เรื่อง: จับได้ 51 พลาด 29)",
        has_ai=True,
        export_name="w03-O-04.png",
    ))

    # ------------------------------------------------------------------ 5. Roles & Main Rule [EXPORT: w03-O-05.png]
    st5 = f"""
    <div class="scene-stage" data-scene="intro-roles">
      <div class="zone-wash wash-teal" style="left:18px;top:18px;width:1420px;height:574px"></div>
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <path d="M 456,216 C 510,216 530,276 584,276" fill="none" stroke="#0f8f8c" stroke-width="5"/>
        <polygon points="594,276 580,268 580,284" fill="#0f8f8c"/>
        <path d="M 1000,216 C 946,216 926,276 872,276" fill="none" stroke="#6d4bb3" stroke-width="5"/>
        <polygon points="862,276 876,268 876,284" fill="#6d4bb3"/>
      </svg>

      <div class="vis-card vc-teal" style="left:36px;top:44px;width:420px;height:368px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;text-align:center">
        <div class="sp sp-person-intern" style="width:126px;height:126px"></div>
        <div class="vc-title" style="color:var(--teal-dark)">ผู้เรียน (นักศึกษาฝึกงาน)</div>
        <div style="font-family:var(--mono);font-size:20px;font-weight:700;color:var(--navy);background:#ffffff;border:1.5px solid var(--teal);border-radius:8px;padding:3px 14px;line-height:1.6">Somchai Student</div>
        <div class="vc-body">แก้ scaling · วัด recall<br>ทดลองสัดส่วนแบ่งข้อมูล · ส่ง PR</div>
      </div>

      <div class="vis-card vc-navy" style="left:598px;top:92px;width:260px;height:320px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;text-align:center;border-width:3px">
        <div class="sp sp-shield-check" style="width:104px;height:104px"></div>
        <div class="btag btag-main" style="position:static">main</div>
        <div class="vc-body" style="font-weight:700;color:var(--navy)">ปลาย <code>main</code><br>เก็บเฉพาะ commit<br>ที่ทีมยอมรับแล้ว</div>
      </div>

      <div class="vis-card vc-purple" style="left:1000px;top:44px;width:420px;height:368px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;text-align:center">
        <div class="sp sp-person-teammate" style="width:126px;height:126px"></div>
        <div class="vc-title" style="color:var(--purple)">เพื่อนร่วมทีม · Nida</div>
        <div style="font-family:var(--mono);font-size:20px;font-weight:700;color:var(--purple);background:#ffffff;border:1.5px solid var(--purple);border-radius:8px;padding:3px 14px;line-height:1.6">Nida Teammate</div>
        <div class="vc-body">เขียนคำอธิบายคอลัมน์ข้อมูล<br>ใน <code>README.md</code> บนกิ่งแยก<br>(จำลองด้วย <code>--local</code>)</div>
      </div>

      <div class="vis-card vc-amber" style="left:36px;top:444px;width:1384px;height:130px;display:flex;align-items:center;justify-content:space-around;gap:18px;padding:12px 24px">
        <div style="display:flex;align-items:center;gap:12px">
          <div class="sp sp-branch-tag" style="width:62px;height:62px;flex:none"></div>
          <div class="vc-body"><b>1. ทดลองบน branch แยก</b><br>ไม่แก้โค้ดลองผิดลองถูกบน <code>main</code></div>
        </div>
        <div style="width:2px;height:74px;background:#e87f1c"></div>
        <div style="display:flex;align-items:center;gap:12px">
          <div class="sp sp-magnifier-review" style="width:62px;height:62px;flex:none"></div>
          <div class="vc-body"><b>2. ตรวจก่อนรวม</b><br>ประวัติยังเก็บร่องรอยทุกการแก้</div>
        </div>
      </div>
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_intro, "บทบาทและกติกา main", "เปิดเรื่อง · ทีมสองคนและกติกาการทำงานบน main",
        "ผู้เรียนกับ Nida แยกทำงานคนละ branch แล้วรวมเฉพาะงานที่ผ่านการตรวจเข้าปลาย <code>main</code>",
        st5,
        "ปลาย <code>main</code> ชี้รุ่นที่ทีมรับ ณ ตอนนั้น ส่วนงานทดลองแยกทำบน branch และตรวจก่อนรวมทุกครั้ง",
        has_ai=True,
        export_name="w03-O-05.png",
    ))

    # ------------------------------------------------------------------ 6. Three Missions (Single continuous Git track)
    st6 = f"""
    <div class="scene-stage" data-scene="intro-missions">
      <div class="zone-wash wash-navy" style="left:18px;top:18px;width:1420px;height:574px"></div>
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <!-- เส้น main หลักตรงกลาง -->
        <line x1="120" y1="316" x2="1340" y2="316" stroke="#12305e" stroke-width="8" stroke-linecap="round"/>
        <polygon points="1364,316 1338,302 1338,330" fill="#12305e"/>
        <!-- วงโค้ง 3 ภารกิจที่แตกออกและรวมกลับเข้า main -->
        <path d="M 190,316 C 220,210 260,180 340,180 L 420,180 C 490,180 515,210 536,316" fill="none" stroke="#0f8f8c" stroke-width="5"/>
        <path d="M 556,316 C 586,422 626,456 710,456 L 800,456 C 874,456 900,422 924,316" fill="none" stroke="#6d4bb3" stroke-width="5"/>
        <path d="M 944,316 C 974,210 1014,180 1100,180 L 1190,180 C 1264,180 1290,210 1314,316" fill="none" stroke="#e87f1c" stroke-width="5"/>
        <!-- จุดบน main -->
        <circle cx="156" cy="316" r="18" fill="#12305e"/>
        <circle cx="546" cy="316" r="18" fill="#0f8f8c"/>
        <circle cx="934" cy="316" r="18" fill="#6d4bb3"/>
        <circle cx="1322" cy="316" r="20" fill="#15803d"/>
      </svg>

      <!-- จุดเริ่ม Week 02 -->
      <div style="position:absolute;left:42px;top:352px;width:230px;z-index:8;text-align:center">
        <div class="btag btag-main" style="position:static">เริ่ม · 5 commit</div>
        <div class="vc-body" style="margin-top:4px"><code>0.880</code> (มีคำเตือน)</div>
      </div>

      <!-- ภารกิจ 1 (ด้านบน) -->
      <div style="position:absolute;left:208px;top:40px;width:364px;z-index:8;display:flex;align-items:center;gap:14px;background:#f2fbfa;border:2.5px solid var(--teal);border-radius:16px;padding:12px 16px;box-shadow:0 6px 16px rgba(15,143,140,0.12)">
        <div class="sp sp-branch-tag" style="width:74px;height:74px;flex:none"></div>
        <div>
          <div class="vc-title" style="color:var(--teal-dark)">LAB 1 · <code>fix/scaling</code></div>
          <div class="vc-body">เพิ่ม <code>StandardScaler</code> + FF<br>→ <code>0.877</code> (6 commit)</div>
        </div>
      </div>

      <!-- ภารกิจ 2 (ด้านล่าง) -->
      <div style="position:absolute;left:552px;top:454px;width:416px;z-index:8;display:flex;align-items:center;gap:14px;background:#f8f4ff;border:2.5px solid var(--purple);border-radius:16px;padding:12px 16px;box-shadow:0 6px 16px rgba(109,75,179,0.12)">
        <div class="sp sp-merge-join" style="width:74px;height:74px;flex:none"></div>
        <div>
          <div class="vc-title" style="color:var(--purple)">LAB 2 · 3-way &amp; Conflict</div>
          <div class="vc-body"><code>recall</code> + Nida + แก้ชน <code>test_size</code><br>→ ฐาน 25% · <code>0.882 / 0.627</code></div>
        </div>
      </div>

      <!-- ภารกิจ 3 (ด้านบนขวา) -->
      <div style="position:absolute;left:954px;top:40px;width:420px;z-index:8;display:flex;align-items:center;gap:14px;background:#fffaf0;border:2.5px solid #e87f1c;border-radius:16px;padding:12px 16px;box-shadow:0 6px 16px rgba(217,119,6,0.12)">
        <div class="sp sp-magnifier-review" style="width:74px;height:74px;flex:none"></div>
        <div>
          <div class="vc-title" style="color:#9a3412">LAB 3 · Pull Request</div>
          <div class="vc-body">ดักจับ leakage <code>0.991</code> → แก้ <code>balanced</code><br>→ <code>0.854 / recall 0.843</code></div>
        </div>
      </div>

      <!-- จุดจบ main -->
      <div style="position:absolute;left:1202px;top:352px;width:228px;z-index:8;text-align:center">
        <div class="btag btag-teal" style="position:static;background:#15803d;border-color:#14532d">จบ · 3 จุดรวม</div>
        <div class="vc-body" style="margin-top:4px"><code>0.854 / 0.843</code></div>
      </div>
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_intro, "สามภารกิจหลัก", "เปิดเรื่อง · เส้นทาง 3 ภารกิจบนสาย main เดียวกัน",
        "แตก branch ออกไปทำทีละภารกิจ แล้วตรวจรวมกลับเข้า <code>main</code> จนครบ 3 ช่วง",
        st6,
        "จาก 5 commit ท้าย Week 02 เพิ่มเป็น 6 หลัง LAB 1, มี merge commit 2 จุดหลัง LAB 2 และรวม PR อีก 1 จุดหลัง LAB 3",
        has_ai=True,
    ))

    # ------------------------------------------------------------------ 7. Config Divider
    slides.append(dark_slide(
        reg, g_cfg, "คั่นตอน · git config", "w03_div_config",
        "ตอนที่ 1 · การตั้งค่า Git (git config)",
        "ใครเป็นผู้เขียน commit<br>และ Git เก็บค่าตั้งไว้ที่ไหน?",
        "เทียบระดับ <code>--global</code> กับ <code>--local</code> ตั้งชื่อกิ่งเริ่มต้น <code>init.defaultBranch</code> และเตรียม <code>pull.rebase false</code>",
        chips=[("--global vs --local", "teal"), ("init.defaultBranch main", ""), ("pull.rebase false", "amber")],
        is_ai=True,
    ))

    # ------------------------------------------------------------------ 8. Config Concept
    cmd_cfg_list = canonical_cmd(76, "git config --list")
    st8 = f"""
    <div class="scene-stage" data-scene="cfg-concept">
      <div class="zone-wash wash-navy" style="left:18px;top:18px;width:1420px;height:574px"></div>
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <line x1="656" y1="228" x2="722" y2="228" stroke="#0f8f8c" stroke-width="5"/>
        <polygon points="732,228 718,220 718,236" fill="#0f8f8c"/>
      </svg>

      <div class="vis-card vc-navy" style="left:36px;top:34px;width:618px;height:404px;display:flex;flex-direction:column;justify-content:space-between;padding:16px 20px">
        <div style="display:flex;align-items:center;gap:14px">
          <div class="sp sp-gear-config" style="width:68px;height:68px;flex:none"></div>
          <div>
            <div class="vc-title">ค่าตั้งต้นของ Git ในเครื่อง</div>
            <div class="vc-body" style="color:var(--muted)">อ่านทั้งหมดด้วย <code class="nowrap">git config --list</code></div>
          </div>
        </div>
        <div class="mini-term" style="position:static;width:100%;height:auto">
          <div class="mt-body" style="padding:10px 14px;line-height:1.45">
            <div><span class="mt-p">$</span>git config --list</div>
            <div class="mt-out"><span class="mt-ok">user.name</span>=Somchai Student
<span class="mt-ok">user.email</span>=student@example.com
<span class="mt-hl">init.defaultbranch</span>=main</div>
          </div>
        </div>
        <div class="vc-body">อ่านทีละคีย์ได้ด้วย <code class="nowrap">git config --global user.name</code> หรือ <code class="nowrap">git config user.email</code></div>
      </div>

      <div class="vis-card vc-teal" style="left:736px;top:34px;width:684px;height:404px;display:flex;flex-direction:column;justify-content:space-between;padding:16px 20px">
        <div style="display:flex;align-items:center;gap:14px">
          <div class="sp sp-commit-node" style="width:68px;height:68px;flex:none"></div>
          <div>
            <div class="vc-title">ทุก commit ประทับชื่อผู้เขียนไว้ถาวร</div>
            <div class="vc-body" style="color:var(--muted)">ตรวจย้อนหลังได้ทันทีด้วย <code class="nowrap">git log -1</code></div>
          </div>
        </div>
        <div class="mini-term" style="position:static;width:100%;height:auto">
          <div class="mt-body" style="padding:10px 14px;line-height:1.42;letter-spacing:-0.03em">
            <div><span class="mt-p">$</span>git log -1</div>
            <div class="mt-out-wrap">commit <span class="mt-hl">0e566e0353f66a75a0de0f379837932054cad7ed</span> (HEAD -&gt; fix/scaling)
<span class="mt-ok">Author: Somchai Student &lt;student@example.com&gt;</span>
Date:   Wed Dec 9 10:06:00 2026 +0700

    Scale features to fix ConvergenceWarning</div>
          </div>
        </div>
      </div>

      <div class="vis-card vc-amber" style="left:36px;top:460px;width:1384px;height:116px;display:flex;align-items:center;gap:18px;padding:10px 24px">
        <div class="sp sp-person-intern" style="width:72px;height:72px;flex:none"></div>
        <div class="vc-body" style="font-size:21px">
          <b>ทำไมต้องตรวจก่อนเริ่มงานทีม:</b> เมื่อมีหลายคนส่ง commit เข้าโปรเจกต์เดียวกัน ช่อง <code>Author:</code> ช่วยระบุได้ว่าใครเปลี่ยนโค้ดหรือพารามิเตอร์ใด
        </div>
      </div>
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_cfg, "ผู้เขียน commit", "ตอนที่ 1 · git config กับช่อง Author ของ commit",
        "Git อ่าน <code>user.name</code> และ <code>user.email</code> จากค่าตั้งไปประทับในทุก commit ที่สร้าง",
        st8,
        "ตรวจค่าที่มีผลทั้งหมดด้วย <code>git config --list</code> หรือตรวจเฉพาะคีย์ด้วย <code>git config --global user.name</code>",
        cmd=cmd_cfg_list,
        cmd_tone="navy",
        has_ai=True,
    ))

    # ==================================================================
    # Scene A (Slides 9–12): Fixed 2-layer config stage coordinates
    # ==================================================================
    # ------------------------------------------------------------------ 9. Scene A Frame 1 [EXPORT: w03-A-01.png]
    st9 = f"""
    <div class="scene-stage" data-scene="A" data-step="global">
      <div class="zone-wash wash-navy" style="left:16px;top:16px;width:1424px;height:444px"></div>
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <line x1="696" y1="228" x2="750" y2="228" stroke="#12305e" stroke-width="5"/>
        <polygon points="760,228 746,220 746,236" fill="#12305e"/>
      </svg>

      <div class="vis-card vc-navy" data-anchor="a-global" style="left:34px;top:34px;width:660px;height:404px;display:flex;flex-direction:column;gap:12px;padding:18px 22px;border-width:3px">
        <div style="display:flex;align-items:center;gap:12px">
          <div class="sp sp-gear-config" style="width:64px;height:64px;flex:none"></div>
          <div>
            <div class="vc-title">ระดับ <code>--global</code> (ทั้งบัญชีผู้ใช้เดียวกัน)</div>
            <div class="vc-body" style="color:var(--muted)">เก็บไว้ในไฟล์ <code>~/.gitconfig</code></div>
          </div>
        </div>
        <div style="background:#ffffff;border:2px solid #9cb4d6;border-radius:12px;padding:12px 16px;font-family:var(--mono);font-size:20px;line-height:1.65;color:var(--navy)">
          <div><b>user.name</b> = Somchai Student</div>
          <div><b>user.email</b> = student@example.com</div>
          <div style="color:var(--teal-dark)"><b>init.defaultBranch</b> = main</div>
        </div>
        <div class="vc-body" style="background:#fff4e5;border:1.5px solid #e87f1c;border-radius:10px;padding:8px 14px;color:#7c2d12">
          สไลด์รุ่นเก่าใช้ชื่อ <code>master</code> — ตั้ง <code>init.defaultBranch main</code> เพื่อให้เมื่อสร้าง repository ใหม่ในเครื่องเริ่มที่ <code>main</code> เสมอ
        </div>
      </div>

      <div class="vis-card" data-anchor="a-local" style="left:762px;top:34px;width:660px;height:404px;display:flex;flex-direction:column;justify-content:space-between;padding:18px 22px">
        <div style="display:flex;align-items:center;gap:12px">
          <div class="sp sp-laptop" style="width:68px;height:68px;flex:none"></div>
          <div>
            <div class="vc-title">ใช้ร่วมกันทุก repo ในบัญชีผู้ใช้นี้</div>
            <div class="vc-body" style="color:var(--muted)">เมื่อยังไม่ได้ตั้งค่าเฉพาะ repo (<code>--local</code>)</div>
          </div>
        </div>
        <div style="display:flex;gap:12px">
          <div style="flex:1;background:#f2fbfa;border:2px solid var(--teal);border-radius:12px;padding:12px;text-align:center">
            <div style="font-family:var(--mono);font-size:20px;font-weight:700;color:var(--teal-dark)">complaint-urgency</div>
            <div class="vc-body">ใช้ Somchai Student<br>กิ่งเริ่มต้น: <code>main</code></div>
          </div>
          <div style="flex:1;background:#f6f9fe;border:2px dashed #94a3b8;border-radius:12px;padding:12px;text-align:center">
            <div style="font-family:var(--mono);font-size:20px;font-weight:700;color:var(--muted);line-height:1.62">โปรเจกต์ใหม่ในอนาคต</div>
            <div class="vc-body">ใช้ Somchai Student<br>กิ่งเริ่มต้น: <code>main</code></div>
          </div>
        </div>
        <div style="background:#e7f8ed;border:1.5px solid #15803d;border-radius:10px;padding:8px 14px;font-size:20px;font-weight:700;color:#14532d;line-height:1.62">
          ตั้งครั้งเดียวต่อบัญชีผู้ใช้ ไม่ต้องตั้งซ้ำทุกโปรเจกต์
        </div>
      </div>

      {mini_term_html(
          '<div><span class="mt-p">$</span>git config init.defaultBranch</div>'
          '<div class="mt-out"><span class="mt-ok">main</span></div>',
          left=34, top=476, width=660, height=114, anchor="a-term"
      )}
      {guess_box_html(
          'ถ้าสร้าง repository ใหม่ในเครื่องหลังจากตั้ง <code>init.defaultBranch main</code><br>กิ่งเริ่มต้นจะได้ชื่ออะไร?',
          left=716, top=476, width=706, height=114, anchor="a-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_cfg, "ตั้งค่า --global", "ตอนที่ 1 · ระดับ --global และ init.defaultBranch",
        "ค่า <code>--global</code> ใน <code>~/.gitconfig</code> ใช้ร่วมกันทุก repo ของบัญชีผู้ใช้นี้ และกำหนดกิ่งเริ่มต้นเป็น <code>main</code>",
        st9,
        "ตรวจค่าปัจจุบันด้วย <code>git config init.defaultBranch</code> — หากยังว่างให้ตั้ง <code>git config --global init.defaultBranch main</code>",
        cmd="git config --global init.defaultBranch main",
        cmd_tone="navy",
        has_ai=True,
        export_name="w03-A-01.png",
        scene_group="A",
    ))

    # ------------------------------------------------------------------ 10. Scene A Frame 2 [EXPORT: w03-A-02.png]
    st10 = f"""
    <div class="scene-stage" data-scene="A" data-step="local">
      <div class="zone-wash wash-purple" style="left:16px;top:16px;width:1424px;height:444px"></div>
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <line x1="762" y1="228" x2="708" y2="228" stroke="#6d4bb3" stroke-width="5"/>
        <polygon points="698,228 712,220 712,236" fill="#6d4bb3"/>
      </svg>

      <div class="vis-card vc-navy" data-anchor="a-global" style="left:34px;top:34px;width:660px;height:404px;display:flex;flex-direction:column;gap:12px;padding:18px 22px;opacity:0.92">
        <div style="display:flex;align-items:center;gap:12px">
          <div class="sp sp-person-intern" style="width:68px;height:68px;flex:none"></div>
          <div>
            <div class="vc-title">ระดับ <code>--global</code> (ไม่ถูกแก้ไข)</div>
            <div class="vc-body" style="color:var(--muted)"><code>~/.gitconfig</code></div>
          </div>
        </div>
        <div style="background:#ffffff;border:2px solid #cbd5e1;border-radius:12px;padding:12px 16px;font-family:var(--mono);font-size:20px;line-height:1.65;color:var(--muted)">
          <div>user.name = Somchai Student</div>
          <div>user.email = student@example.com</div>
        </div>
        <div class="mini-term" style="position:static;width:100%;height:auto">
          <div class="mt-body">
            <div><span class="mt-p">$</span>git config --global user.name</div>
            <div class="mt-out"><span class="mt-ok">Somchai Student</span></div>
          </div>
        </div>
      </div>

      <div class="vis-card vc-purple" data-anchor="a-local" style="left:762px;top:34px;width:660px;height:404px;display:flex;flex-direction:column;gap:12px;padding:18px 22px;border-width:3px">
        <div style="display:flex;align-items:center;gap:12px">
          <div class="sp sp-person-teammate" style="width:68px;height:68px;flex:none"></div>
          <div>
            <div class="vc-title" style="color:var(--purple)">ระดับ <code>--local</code> (ตัวอย่างสำหรับ LAB 2)</div>
            <div class="vc-body" style="color:var(--muted)">เก็บใน <code>.git/config</code> ของ <code>complaint-urgency</code></div>
          </div>
        </div>
        <div style="background:#ffffff;border:2.5px solid var(--purple);border-radius:12px;padding:12px 16px;font-family:var(--mono);font-size:20px;line-height:1.65;color:var(--purple)">
          <div><b>user.name</b> = Nida Teammate</div>
          <div><b>user.email</b> = nida@example.com</div>
        </div>
        <div style="background:#f1ebfc;border:1.5px solid var(--purple);border-radius:10px;padding:8px 14px;font-size:20px;font-weight:700;color:#53388d;line-height:1.62">
          เปลี่ยนบทบาทจริงใน LAB 2 ขั้น 3–4 (ตั้งและคืนทั้งชื่อ+อีเมลครบคู่)
        </div>
      </div>

      {mini_term_html(
          '<div><span class="mt-p">$</span>git config user.name</div>'
          '<div class="mt-out"><span class="mt-pur">Nida Teammate</span></div>',
          left=34, top=476, width=660, height=114, anchor="a-term"
      )}
      {guess_box_html(
          'ถ้าเปิดอีก repository อื่นในบัญชีผู้ใช้เดียวกัน <code>git config user.name</code><br>จะได้ชื่อใคร ระหว่าง Nida กับชื่อเดิมของคุณ?',
          left=716, top=476, width=706, height=114, anchor="a-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_cfg, "ตั้งค่า --local", "ตอนที่ 1 · --local ทับ --global เฉพาะใน repo นี้",
        "ค่า <code>--local</code> ใน <code>.git/config</code> มีสิทธิ์เหนือกว่า <code>--global</code> เฉพาะในโปรเจกต์ปัจจุบัน",
        st10,
        "ภาพตัวอย่างสำหรับ LAB 2 ขั้นที่ 3–4 (ยังไม่เปลี่ยนค่าตอนนี้ — ตอนฝึกจริงจะจด ตั้ง และคืนทั้ง <code>--local user.name</code> กับ <code>user.email</code> ครบคู่)",
        cmd=None,
        has_ai=True,
        export_name="w03-A-02.png",
        scene_group="A",
    ))

    # ------------------------------------------------------------------ 11. Scene A Frame 3 [EXPORT: w03-A-03.png]
    cmd_pull_rebase = canonical_cmd(131, "git config --global pull.rebase false")
    st11 = f"""
    <div class="scene-stage" data-scene="A" data-step="pull-rebase">
      <div class="zone-wash wash-amber" style="left:16px;top:16px;width:1424px;height:444px"></div>
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <line x1="696" y1="228" x2="750" y2="228" stroke="#e87f1c" stroke-width="5"/>
        <polygon points="760,228 746,220 746,236" fill="#e87f1c"/>
      </svg>

      <div class="vis-card vc-navy" data-anchor="a-global" style="left:34px;top:34px;width:660px;height:404px;display:flex;flex-direction:column;justify-content:space-between;padding:18px 22px">
        <div class="vc-title">เมื่อเครื่องกับ GitHub มี commit แยกกันคนละทาง</div>
        <div style="position:relative;height:200px">
          <svg viewBox="0 0 612 200" width="612" height="200" style="position:absolute;left:0;top:0;pointer-events:none" aria-hidden="true">
            <path d="M 136,100 C 194,100 196,46 256,46" fill="none" stroke="#6d4bb3" stroke-width="5" stroke-linecap="round"/>
            <path d="M 136,100 C 194,100 196,154 256,154" fill="none" stroke="#0f8f8c" stroke-width="5" stroke-linecap="round"/>
            <circle cx="136" cy="100" r="15" fill="#12305e"/>
            <circle cx="268" cy="46" r="15" fill="#6d4bb3"/>
            <circle cx="268" cy="154" r="15" fill="#0f8f8c"/>
          </svg>
          <div style="position:absolute;left:22px;top:80px;font-size:20px;font-weight:700;color:var(--navy);line-height:1.62">ฐานร่วม</div>
          <div style="position:absolute;left:296px;top:22px;background:#f1ebfc;border:2px solid var(--purple);border-radius:10px;padding:4px 14px;font-size:20px;font-weight:700;color:#53388d;line-height:1.62">บน GitHub (<code>origin/main</code>)</div>
          <div style="position:absolute;left:296px;top:130px;background:#e3f5f4;border:2px solid var(--teal);border-radius:10px;padding:4px 14px;font-size:20px;font-weight:700;color:#0b5d5b;line-height:1.62">ในเครื่อง (<code>main</code>)</div>
        </div>
        <div class="vc-body" style="color:var(--muted)">ถ้ายังไม่กำหนดวิธีรวมไว้ เมื่อประวัติแตกทาง <code>git pull</code> จะหยุดพร้อมแจ้งข้อผิดพลาด</div>
      </div>

      <div class="vis-card vc-amber" data-anchor="a-local" style="left:762px;top:34px;width:660px;height:404px;display:flex;flex-direction:column;justify-content:space-between;padding:18px 22px;border-width:3px">
        <div style="display:flex;align-items:center;gap:14px">
          <div class="sp sp-merge-join" style="width:74px;height:74px;flex:none"></div>
          <div>
            <div class="vc-title" style="color:#9a3412">ตั้ง <code>pull.rebase false</code> กันไว้</div>
            <div class="vc-body">สั่งให้ <code>git pull</code> รวมประวัติที่แตกทางด้วย <b>merge</b></div>
          </div>
        </div>
        <div style="background:#ffffff;border:2px solid #e87f1c;border-radius:12px;padding:12px 16px;font-size:20px;font-weight:700;color:var(--navy);line-height:1.62">
          • เก็บประวัติจริงทั้งสองฝั่งไว้ครบ ไม่เขียนประวัติใหม่<br>
          • หมายเหตุ: <code>git pull</code> ใน LAB 3 เป็น Fast-forward อยู่แล้ว การตั้งค่านี้กันไว้สำหรับงานทีมจริงเมื่อประวัติแตกทาง
        </div>
      </div>

      {mini_term_html(
          '<div><span class="mt-p">$</span>git config pull.rebase</div>'
          '<div class="mt-out"><span class="mt-ok">false</span></div>',
          left=34, top=476, width=660, height=114, anchor="a-term"
      )}
      {guess_box_html(
          'เมื่อเครื่องกับ GitHub มี commit ใหม่แยกกันคนละฝั่ง การตั้ง <code>pull.rebase false</code><br>สั่งให้ <code>git pull</code> ใช้วิธีใดรวมประวัติ?',
          left=716, top=476, width=706, height=114, anchor="a-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_cfg, "ตั้งค่า pull.rebase", "ตอนที่ 1 · เตรียม pull.rebase false สำหรับงานทีม",
        "ตั้ง <code>pull.rebase false</code> เพื่อให้ <code>git pull</code> รวมประวัติแบบ merge เมื่อเครื่องกับ GitHub แตกทาง",
        st11,
        "ใน LAB 1 ขั้นที่ 2 เราตั้งค่านี้แบบ <code>--global</code> เป็นมาตรฐานทีม แล้วตรวจผลให้ได้ <code>false</code>",
        cmd=cmd_pull_rebase,
        cmd_tone="amber",
        has_ai=True,
        export_name="w03-A-03.png",
        scene_group="A",
    ))

    # ------------------------------------------------------------------ 12. Scene A Frame 4 [EXPORT: w03-A-04.png]
    cmd_log_one = canonical_cmd(307, "git log -1")
    st12 = f"""
    <div class="scene-stage" data-scene="A" data-step="identity-vs-auth">
      <div class="zone-wash wash-teal" style="left:16px;top:16px;width:1424px;height:444px"></div>

      <div class="vis-card vc-purple" data-anchor="a-global" style="left:34px;top:34px;width:660px;height:404px;display:flex;flex-direction:column;justify-content:space-between;padding:16px 20px;border-width:3px">
        <div style="display:flex;align-items:center;gap:14px">
          <div class="sp sp-person-teammate" style="width:66px;height:66px;flex:none"></div>
          <div>
            <div class="vc-title" style="color:var(--purple)">1 · ตัวตนใน Git (<code>git config</code>)</div>
            <div class="vc-body">เป็นค่าเริ่มต้นของทั้งผู้เขียน (<code>Author</code>) และผู้บันทึก commit</div>
          </div>
        </div>
        <div class="mini-term" style="position:static;width:100%;height:auto">
          <div class="mt-body" style="padding:8px 12px;line-height:1.38;letter-spacing:-0.035em">
            <div><span class="mt-p">$</span>git log -1</div>
            <div class="mt-out-wrap">commit <span class="mt-hl">7c4bf400f0cf81df00893a6356d9aa888ddf4a6f</span> (HEAD -&gt; docs/data-columns)
<span class="mt-pur">Author: Nida Teammate &lt;nida@example.com&gt;</span>
Date:   Wed Dec 9 10:08:00 2026 +0700
    Describe data columns in README</div>
          </div>
        </div>
        <div class="vc-body" style="color:#53388d;font-weight:700">เปลี่ยนชื่อในเครื่องได้อิสระ แต่ไม่ได้ให้สิทธิ์เข้า repo คนอื่น</div>
      </div>

      <div style="position:absolute;left:700px;top:194px;width:56px;height:56px;border-radius:50%;background:#c92a2a;color:#ffffff;font-family:var(--mono);font-size:32px;font-weight:700;display:flex;align-items:center;justify-content:center;z-index:10;box-shadow:0 6px 14px rgba(201,42,42,0.28)">≠</div>

      <div class="vis-card vc-teal" data-anchor="a-local" style="left:762px;top:34px;width:660px;height:404px;display:flex;flex-direction:column;justify-content:space-between;padding:18px 22px;border-width:3px">
        <div style="display:flex;align-items:center;gap:14px">
          <div class="sp sp-vault" style="width:72px;height:72px;flex:none"></div>
          <div>
            <div class="vc-title" style="color:var(--teal-dark)">2 · บัญชี GitHub และ PAT</div>
            <div class="vc-body">ใช้ยืนยันตัวตนและตรวจสิทธิ์ตอน <code>git push</code></div>
          </div>
        </div>
        <div style="background:#ffffff;border:2px solid var(--teal);border-radius:12px;padding:14px 18px;font-size:20px;font-weight:700;color:var(--navy);line-height:1.65">
          • <b>SSH container:</b> รหัส <code>passwd</code> (เข้าเครื่องฝึก)<br>
          • <b>GitHub HTTPS:</b> Username + <b>PAT</b> (สิทธิ์ push / PR)<br>
          • ห้ามวาง PAT ใน URL, ไฟล์โค้ด หรือภาพหน้าจอ
        </div>
        <div class="vc-body" style="color:var(--teal-dark);font-weight:700">ตั้ง <code>credential.helper cache</code> เพื่อจำ PAT ชั่วคราว</div>
      </div>

      {mini_term_html(
          '<div style="display:flex;gap:18px">'
          '  <div style="flex:1"><div><span class="mt-p">$</span>git config user.name</div><div class="mt-out"><span class="mt-ok">Somchai Student</span></div></div>'
          '  <div style="flex:1.1;border-left:1.5px solid #2b446b;padding-left:16px"><div><span class="mt-p">$</span>git config user.email</div><div class="mt-out"><span class="mt-ok">student@example.com</span></div></div>'
          '</div>',
          left=34, top=476, width=660, height=114, anchor="a-term"
      )}
      {guess_box_html(
          'ถ้าตั้ง <code>--local user.name</code> เป็น Nida แล้วสั่ง <code>git push</code> GitHub จะตรวจสิทธิ์<br>จากชื่อใน <code>--local</code> หรือจากบัญชีและ PAT ที่ล็อกอิน?',
          left=716, top=476, width=706, height=114, anchor="a-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_cfg, "ตัวตน Git ≠ GitHub", "ตอนที่ 1 · แยกตัวตน Git ออกจากสิทธิ์บน GitHub",
        "<code>user.name</code> ใน Git กำหนดชื่อผู้เขียนและผู้บันทึก commit ส่วนสิทธิ์ push ตรวจจากบัญชี GitHub และ PAT",
        st12,
        "รหัส SSH ของ container (<code>passwd</code>), ชื่อใน <code>git config</code> และ PAT ของ GitHub เป็นข้อมูลคนละชุดกัน",
        cmd=cmd_log_one,
        cmd_tone="teal",
        has_ai=True,
        export_name="w03-A-04.png",
        scene_group="A",
    ))

    # ------------------------------------------------------------------ 13. Branch Divider
    slides.append(dark_slide(
        reg, g_br, "คั่นตอน · branch", "w03_div_branch",
        "ตอนที่ 2 · ป้าย branch และตัวชี้ HEAD",
        "แยกการทดลองโมเดลอย่างไร<br>โดยไม่กระทบ <code>main</code>?",
        "เข้าใจธรรมชาติของ <b>branch</b> (ป้ายชี้ commit) ตัวชี้ <b>HEAD</b> และการสลับกิ่งด้วย <code>git switch</code>",
        chips=[("5 commit → ป้าย branch", "teal"), ("HEAD และ *", "amber"), ("git switch", "")],
        is_ai=True,
    ))

    # ------------------------------------------------------------------ 14. Why Branch (Visual messy files vs clean branching graph)
    st14 = f"""
    <div class="scene-stage" data-scene="br-why">
      <div class="zone-wash wash-red" style="left:18px;top:18px;width:1420px;height:186px;border:2px dashed #fca5a5"></div>
      <div class="zone-wash wash-teal" style="left:18px;top:220px;width:1420px;height:370px;border:2px solid #99d6d2"></div>
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <!-- เส้นกราฟกิ่งที่สะอาดในโซนล่าง -->
        <line x1="270" y1="408" x2="1080" y2="408" stroke="#12305e" stroke-width="6"/>
        <path d="M 520,408 C 580,408 590,320 660,320 L 900,320" fill="none" stroke="#0f8f8c" stroke-width="5"/>
        <path d="M 520,408 C 580,408 590,502 660,502 L 900,502" fill="none" stroke="#6d4bb3" stroke-width="5"/>
        <circle cx="320" cy="408" r="14" fill="#12305e"/>
        <circle cx="520" cy="408" r="16" fill="#12305e"/>
        <circle cx="780" cy="320" r="16" fill="#0f8f8c"/>
        <circle cx="780" cy="502" r="16" fill="#6d4bb3"/>
      </svg>

      <!-- โซนบน: วิธีเดิม (ก๊อปปี้หลายชื่อไฟล์) -->
      <div style="position:absolute;left:36px;top:36px;z-index:8;display:flex;align-items:center;gap:14px">
        <div class="sp sp-stop" style="width:68px;height:68px;flex:none"></div>
        <div>
          <div class="vc-title" style="color:#991b1b">วิธีเสี่ยง: แก้ตรงบน <code>main</code> หรือก๊อปปี้ไฟล์หลายชื่อ</div>
          <div class="vc-body" style="color:#7f1d1d">ทดลองพลาดแล้วรุ่น <code>0.880</code> พังทันที · สองคนแก้ไฟล์เดียวกันทับกันเอง</div>
        </div>
      </div>
      <div style="position:absolute;left:36px;top:128px;z-index:8;display:flex;gap:14px;align-items:center">
        <span class="file-chip red"><span class="sp sp-file-py" style="width:22px;height:22px;display:inline-block"></span>train_final.py</span>
        <span class="file-chip red"><span class="sp sp-file-py" style="width:22px;height:22px;display:inline-block"></span>train_final2.py</span>
        <span class="file-chip red"><span class="sp sp-file-py" style="width:22px;height:22px;display:inline-block"></span>train_v3_test.py</span>
        <span class="file-chip red"><span class="sp sp-file-py" style="width:22px;height:22px;display:inline-block"></span>train_OK_REAL.py</span>
      </div>

      <!-- โซนล่าง: ใช้ branch แยกสายบนไฟล์ train.py เดียว -->
      <div style="position:absolute;left:36px;top:236px;z-index:8;display:flex;align-items:center;gap:12px">
        <div class="sp sp-shield-check" style="width:62px;height:62px;flex:none"></div>
        <div class="vc-title" style="color:var(--teal-dark)">ใช้ <code>branch</code>: ไฟล์ชื่อเดิม <code>train.py</code> แต่แยกสายทดลองชัดเจน</div>
      </div>

      <div class="btag btag-teal" style="left:920px;top:296px">fix/scaling</div>
      <div class="vc-body" style="position:absolute;left:1108px;top:300px;z-index:8;color:#0b5d5b">ลอง StandardScaler</div>

      <div class="btag btag-main" style="left:1094px;top:384px">main</div>
      <div class="vc-body" style="position:absolute;left:1202px;top:388px;z-index:8;color:var(--navy)">รุ่นที่ตรวจผ่านแล้ว</div>

      <div class="btag btag-purple" style="left:920px;top:478px">docs/data-columns</div>
      <div class="vc-body" style="position:absolute;left:1182px;top:482px;z-index:8;color:#53388d">Nida ทำคู่ขนาน</div>

      <div style="position:absolute;left:42px;top:492px;z-index:8;background:#ffffff;border:2px solid var(--teal);border-radius:12px;padding:8px 16px;font-size:20px;font-weight:700;color:#0b5d5b;line-height:1.62">
        ล้มเหลวก็ทิ้งกิ่งได้ <code>main</code> นิ่งเหมือนเดิม · สำเร็จค่อยรวมกลับ
      </div>
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_br, "ทำไมต้องแยก branch", "ตอนที่ 2 · ทำไมงาน ML ต้องใช้ branch",
        "แยกการทดลองแต่ละเรื่องออกไปบน branch แทนการแก้ตรงบน <code>main</code> หรือคัดลอกไฟล์หลายชื่อ",
        st14,
        "ไฟล์ยังคงชื่อ <code>train.py</code> และ <code>result.txt</code> เดียวกันทุกกิ่ง แต่ Git แยกเส้นประวัติและสลับไฟล์ให้ตามกิ่งที่เลือก",
        has_ai=True,
    ))

    # ==================================================================
    # Scene B (Slides 15–19): Fixed 5-commit grid
    # ==================================================================
    nodes5, links5 = render_commit_nodes_and_links(count=5, tip_idx=4)
    tip5_x = GRID_CX[4]  # 974

    # ------------------------------------------------------------------ 15. Scene B Frame 1 (5 commits)
    cmd_log_oneline = canonical_cmd(110, "git log --oneline")
    st15 = f"""
    <div class="scene-stage" data-scene="B" data-step="5-commits">
      <div class="zone-wash wash-navy" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div style="position:absolute;left:28px;top:36px;z-index:8;background:#ffffff;border:2px solid #cbd5e1;border-radius:12px;padding:6px 18px;font-size:20px;font-weight:700;color:var(--navy);line-height:1.62">
        สายประวัติ 5 commit จาก Week 02 · ลูกศรชี้ไปหา commit ก่อนหน้า (parent)
      </div>
      {nodes5}
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links5}
      </svg>
      {mini_term_html(
          '<div><span class="mt-p">$</span>git log --oneline</div>'
          '<div class="mt-out-wrap"><span class="mt-hl">22fb8b1</span> (HEAD -&gt; main, origin/main, origin/HEAD) Put days_late back: accuracy returns to 0.880</div>',
          left=16, top=484, width=722, height=114, anchor="b-term",
          body_style="padding:8px 14px;line-height:1.42;letter-spacing:-0.03em"
      )}
      {guess_box_html(
          'จากสายประวัติ 5 commit นี้ commit รหัสใดเก็บผลรุ่นล่าสุด<br>(<code>accuracy = 0.880</code>) ของ Week 02?',
          left=754, top=484, width=686, height=114, anchor="b-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_br, "5 commit เริ่มต้น", "ตอนที่ 2 · ทบทวนสายประวัติจาก Week 02",
        "จุดเริ่มต้นของ Week 03 คือสายประวัติ 5 commit ที่เรียงต่อกันจนถึง <code>22fb8b1</code>",
        st15,
        "แต่ละ commit ชี้กลับไปหา commit ก่อนหน้า (parent) · รหัส commit ของแต่ละเครื่องต่างกัน ให้ดูข้อความและรูปกราฟ",
        cmd=cmd_log_oneline,
        cmd_tone="navy",
        has_ai=True,
        scene_group="B",
    ))

    # ------------------------------------------------------------------ 16. Scene B Frame 2 [EXPORT: w03-B-01.png]
    st16 = f"""
    <div class="scene-stage" data-scene="B" data-step="main-tag">
      <div class="zone-wash wash-navy" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div style="position:absolute;left:28px;top:36px;z-index:8;background:#e9eff8;border:2px solid var(--navy);border-radius:12px;padding:6px 18px;font-size:20px;font-weight:700;color:var(--navy);line-height:1.62">
        <b>branch</b> คือป้ายชื่อขนาดเล็กที่ชี้ไปยัง commit หนึ่งตัว — ตอนนี้ป้าย <code>main</code> ชี้ที่ <code>22fb8b1</code>
      </div>

      <div class="sp sp-branch-tag sp-abs" data-anchor="b-tag-main-sp" style="left:878px;top:56px;width:44px;height:54px"></div>
      <div class="btag btag-main" data-anchor="b-tag-main" style="left:928px;top:60px">main</div>

      {nodes5}
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links5}
        <line x1="{tip5_x}" y1="110" x2="{tip5_x}" y2="186" stroke="#12305e" stroke-width="4.5"/>
        <polygon points="{tip5_x},195 {tip5_x - 8},182 {tip5_x + 8},182" fill="#12305e"/>
      </svg>

      <div class="vis-card vc-navy" style="left:16px;top:484px;width:722px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 18px">
        <div class="sp sp-branch-tag" style="width:56px;height:56px;flex:none"></div>
        <div class="vc-body">
          ป้าย <code>main</code> เก็บเพียงรหัส commit ปลายสุด (<code>22fb8b1</code>)<br>
          Git ไล่ย้อนลูกศร parent จาก <code>22fb8b1</code> กลับไปถึง <code>e4f237e</code>
        </div>
      </div>
      {guess_box_html(
          'เมื่อสร้าง commit ใหม่สำเร็จบน <code>main</code> ป้าย <code>main</code> จะค้างที่ <code>22fb8b1</code><br>หรือเลื่อนตามไปชี้ commit ใหม่?',
          left=754, top=484, width=686, height=114, anchor="b-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_br, "ป้าย main", "ตอนที่ 2 · branch คือป้ายชี้ commit",
        "ป้าย <code>main</code> ไม่ใช่โฟลเดอร์ แต่เป็นตัวชี้ที่แปะอยู่บน commit ล่าสุดของสายนั้น (<code>22fb8b1</code>)",
        st16,
        "เมื่อมี commit ใหม่บนสายใด ป้ายชื่อของสายนั้นจะเลื่อนไปชี้ commit ใหม่โดยอัตโนมัติ",
        has_ai=True,
        export_name="w03-B-01.png",
        scene_group="B",
    ))

    # ------------------------------------------------------------------ 17. Scene B Frame 3 (Future branches preview)
    st17 = f"""
    <div class="scene-stage" data-scene="B" data-step="future-branches">
      <div class="zone-wash wash-teal" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div style="position:absolute;left:28px;top:36px;z-index:8;background:#ffffff;border:2px solid var(--teal);border-radius:12px;padding:6px 18px;font-size:20px;font-weight:700;color:var(--teal-dark);line-height:1.62">
        จากจุดเดียวกัน (<code>22fb8b1</code>) เราแตกกิ่งไปลองหลายแนวทางได้โดย <code>main</code> ไม่สะเทือน
      </div>

      <div class="sp sp-branch-tag sp-abs" style="left:878px;top:56px;width:44px;height:54px"></div>
      <div class="btag btag-main" style="left:928px;top:60px">main</div>

      {nodes5}

      <div class="cnode cn-ghost" style="left:1148px;top:92px;width:270px;height:86px;border-color:var(--teal)">
        <div style="font-family:var(--mono);font-size:20px;font-weight:700;color:var(--teal-dark)">fix/scaling</div>
        <div class="vc-body">ลอง StandardScaler</div>
      </div>
      <div class="cnode cn-ghost" style="left:1148px;top:210px;width:270px;height:86px;border-color:var(--purple)">
        <div style="font-family:var(--mono);font-size:20px;font-weight:700;color:var(--purple)">docs/data-columns</div>
        <div class="vc-body">Nida เขียน README</div>
      </div>
      <div class="cnode cn-ghost" style="left:1148px;top:328px;width:270px;height:86px;border-color:#e87f1c">
        <div style="font-family:var(--mono);font-size:20px;font-weight:700;color:#b45309">exp/oversample</div>
        <div class="vc-body">ลองเพิ่ม recall</div>
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links5}
        <line x1="{tip5_x}" y1="110" x2="{tip5_x}" y2="186" stroke="#12305e" stroke-width="4.5"/>
        <polygon points="{tip5_x},195 {tip5_x - 8},182 {tip5_x + 8},182" fill="#12305e"/>
        <path d="M 1064,232 C 1106,232 1106,135 1144,135" fill="none" stroke="#0f8f8c" stroke-width="4" stroke-dasharray="7 5"/>
        <line x1="1064" y1="252" x2="1144" y2="252" stroke="#6d4bb3" stroke-width="4" stroke-dasharray="7 5"/>
        <path d="M 1064,272 C 1106,272 1106,370 1144,370" fill="none" stroke="#e87f1c" stroke-width="4" stroke-dasharray="7 5"/>
      </svg>

      <div class="vis-card vc-teal" style="left:16px;top:484px;width:722px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 18px">
        <div class="sp sp-shield-check" style="width:58px;height:58px;flex:none"></div>
        <div class="vc-body">
          ตั้งชื่อ branch ให้สื่อประเภทงาน เช่น <code>fix/...</code>, <code>metric/...</code>,<br>
          <code>docs/...</code>, <code>exp/...</code> เพื่อให้อ่านกราฟง่ายทั้งทีม
        </div>
      </div>
      {guess_box_html(
          'ถ้าการทดลองบนกิ่งแยกได้ผลแย่ลง รุ่นบน <code>main</code> ที่ <code>22fb8b1</code><br>จะได้รับผลกระทบหรือไม่?',
          left=754, top=484, width=686, height=114, anchor="b-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_br, "กิ่งทดลองที่เป็นไปได้", "ตอนที่ 2 · แตกกิ่งแยกงาน ML แต่ละแนวทาง",
        "จาก <code>22fb8b1</code> แตกได้หลายกิ่งทดลองพร้อมกันโดยไม่รบกวนรุ่นที่ใช้งานอยู่บน <code>main</code>",
        st17,
        "ตั้งชื่อกิ่งตามวัตถุประสงค์ (<code>fix/</code>, <code>metric/</code>, <code>docs/</code>, <code>exp/</code>) ช่วยให้ทีมเข้าใจทันทีว่ากิ่งนี้ทำอะไร",
        has_ai=True,
        scene_group="B",
    ))

    # ------------------------------------------------------------------ 18. Scene B Frame 4 [EXPORT: w03-B-02.png]
    st18 = f"""
    <div class="scene-stage" data-scene="B" data-step="two-tags">
      <div class="zone-wash wash-teal" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div style="position:absolute;left:28px;top:36px;z-index:8;background:#ffffff;border:2px solid var(--navy);border-radius:12px;padding:6px 18px;font-size:20px;font-weight:700;color:var(--navy);line-height:1.62">
        ตอนสร้าง branch ใหม่ Git แค่แปะป้ายเพิ่มอีกใบที่ commit เดิม — <b>ไม่ได้คัดลอกไฟล์ซ้ำ</b>
      </div>

      <div class="sp sp-branch-tag sp-abs" style="left:878px;top:56px;width:44px;height:54px"></div>
      <div class="btag btag-main" style="left:928px;top:60px">main</div>

      {nodes5}

      <div class="sp sp-branch-tag sp-abs" style="left:842px;top:368px;width:46px;height:56px"></div>
      <div class="btag btag-teal" style="left:894px;top:370px">fix/model</div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links5}
        <line x1="{tip5_x}" y1="110" x2="{tip5_x}" y2="186" stroke="#12305e" stroke-width="4.5"/>
        <polygon points="{tip5_x},195 {tip5_x - 8},182 {tip5_x + 8},182" fill="#12305e"/>
        <line x1="{tip5_x}" y1="368" x2="{tip5_x}" y2="314" stroke="#0f8f8c" stroke-width="4.5"/>
        <polygon points="{tip5_x},305 {tip5_x - 8},318 {tip5_x + 8},318" fill="#0f8f8c"/>
      </svg>

      <div class="vis-card vc-navy" style="left:16px;top:484px;width:722px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 18px">
        <div class="sp sp-commit-node" style="width:54px;height:54px;flex:none"></div>
        <div class="vc-body">
          ทั้ง <code>main</code> และ <code>fix/model</code> ชี้ที่ <code>22fb8b1</code> ตัวเดียวกัน<br>
          การสร้าง branch ใน Git จึงเร็วมากและแทบไม่กินพื้นที่ดิสก์
        </div>
      </div>
      {guess_box_html(
          'การเพิ่มป้าย branch ใหม่ที่ <code>22fb8b1</code> ทำให้ขนาดไฟล์โค้ดและประวัติ commit<br>เพิ่มขึ้นเป็นสองเท่าหรือไม่?',
          left=754, top=484, width=686, height=114, anchor="b-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_br, "สองป้ายชี้จุดเดียวกัน", "ตอนที่ 2 · สร้าง branch = แปะป้ายเพิ่มที่ commit เดิม",
        "เมื่อเพิ่งสร้าง <code>fix/model</code> ทั้งสองป้ายจะชี้ที่ <code>22fb8b1</code> เหมือนกันโดยไม่คัดลอกไฟล์",
        st18,
        "ป้าย branch เป็นเพียงตัวชี้ขนาดเล็ก (40 ตัวอักษรของ commit) จึงแตก branch ใหม่ได้ทันทีทุกครั้งที่อยากทดลอง",
        has_ai=True,
        export_name="w03-B-02.png",
        scene_group="B",
    ))

    # ------------------------------------------------------------------ 19. Scene B Frame 5 (Lead-in to HEAD)
    st19 = f"""
    <div class="scene-stage" data-scene="B" data-step="which-moves">
      <div class="zone-wash wash-amber" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div style="position:absolute;left:28px;top:36px;z-index:8;background:#fff4e5;border:2px solid #e87f1c;border-radius:12px;padding:6px 18px;font-size:20px;font-weight:700;color:#9a3412;line-height:1.62">
        ปัญหาชวนคิด: ตอนนี้ทั้ง <code>main</code> และ <code>fix/model</code> ชี้อยู่ที่ <code>22fb8b1</code> เหมือนกันทั้งคู่
      </div>

      <div class="sp sp-branch-tag sp-abs" style="left:878px;top:56px;width:44px;height:54px"></div>
      <div class="btag btag-main" style="left:928px;top:60px">main</div>

      {nodes5}

      <div class="sp sp-branch-tag sp-abs" style="left:842px;top:368px;width:46px;height:56px"></div>
      <div class="btag btag-teal" style="left:894px;top:370px">fix/model</div>

      <div class="cnode cn-ghost" style="left:1102px;top:198px;width:176px;height:104px;border-color:#e87f1c;background:#fffaf0;align-items:center">
        <div style="font-family:var(--mono);font-size:32px;font-weight:700;color:#e87f1c">?</div>
        <div style="font-size:20px;font-weight:700;color:#9a3412;line-height:1.62">commit ใหม่</div>
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links5}
        <line x1="{tip5_x}" y1="110" x2="{tip5_x}" y2="186" stroke="#12305e" stroke-width="4.5"/>
        <polygon points="{tip5_x},195 {tip5_x - 8},182 {tip5_x + 8},182" fill="#12305e"/>
        <line x1="{tip5_x}" y1="368" x2="{tip5_x}" y2="314" stroke="#0f8f8c" stroke-width="4.5"/>
        <polygon points="{tip5_x},305 {tip5_x - 8},318 {tip5_x + 8},318" fill="#0f8f8c"/>
        <line x1="1074" y1="250" x2="1100" y2="250" stroke="#e87f1c" stroke-width="4" stroke-dasharray="6 4"/>
        <polygon points="1064,250 1076,243 1076,257" fill="#e87f1c"/>
      </svg>

      <div class="vis-card vc-navy" style="left:16px;top:484px;width:722px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 18px">
        <div class="sp sp-head-pin" style="width:58px;height:64px;flex:none"></div>
        <div class="vc-body">
          Git ต้องมี <b>ตัวชี้ตำแหน่งปัจจุบัน</b> อีกหนึ่งตัว<br>
          เพื่อบอกว่าเรากำลังยืนอยู่บนป้ายไหน — นั่นคือ <b><code>HEAD</code></b>
        </div>
      </div>
      {guess_box_html(
          'เมื่อทั้ง <code>main</code> และ <code>fix/model</code> ชี้ที่ <code>22fb8b1</code> เหมือนกัน<br>Git ใช้ตัวชี้ใดบอกว่า commit ใหม่ที่จะสร้างจะเลื่อนป้ายใด?',
          left=754, top=484, width=686, height=114, anchor="b-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_br, "ป้ายไหนจะขยับ", "ตอนที่ 2 · เตรียมเข้าสู่ตัวชี้ HEAD",
        "เมื่อสองป้ายชี้จุดเดียวกัน Git ใช้ตัวชี้ <code>HEAD</code> ระบุว่าเรากำลังทำงานอยู่บนป้ายใด",
        st19,
        "ในชุดถัดไปเราจะดูว่า <code>HEAD</code> ชี้ที่ป้ายไหนก่อนและหลังสั่ง <code>git branch</code> กับ <code>git switch</code>",
        has_ai=True,
        scene_group="B",
    ))

    return slides
