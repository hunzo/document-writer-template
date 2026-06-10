# Document Writer Template

Template สำหรับเริ่มโครงการจัดทำคู่มือหรือเอกสารปฏิบัติงานภาษาไทยแบบมีโครงสร้าง เหมาะสำหรับคู่มือราชการ คู่มือหน่วยงาน คู่มือระบบงาน คู่มือปฏิบัติงาน และเอกสารมาตรฐานภายในองค์กร

เป้าหมายของ template นี้คือให้สามารถคัดลอกทั้งโฟลเดอร์ไปสร้าง repository ใหม่ แล้วเริ่มทำงานได้ทันที โดยมี agent instructions, โครงร่างเอกสาร, render pipeline, review checklist และเครื่องมือตรวจคุณภาพพื้นฐานครบในชุดเดียว

## Project Review

Template นี้ออกแบบจาก workflow การจัดทำเอกสารที่มีลักษณะดังนี้:

- ใช้ Markdown เป็นไฟล์ต้นฉบับใน `draft/`
- รวมเอกสารหลายบทเป็นไฟล์เดียวที่ `render/combined_manual.md`
- รองรับ Mermaid diagrams และแปลงเป็น PNG สำหรับ export เป็น DOCX
- รองรับรูปภาพประกอบผ่าน `assets/images/` และคัดลอกไปยัง `render/photo/`
- ใช้ `pythainlp` ช่วย review ประโยคภาษาไทยที่ยาวเกินไปหรือเสี่ยงต่อการจัดหน้า DOCX ยาก
- ใช้ `pandoc` export เป็น `render/output.docx`
- มี `AGENTS.md` และ `CONTEXT.md` เพื่อให้ agent ทำงานต่อเนื่องและรักษามาตรฐานเอกสาร

แนวคิดสำคัญคือ **แก้ `draft/` ก่อนเสมอ แล้ว rebuild/render/export จาก source เดียวกัน** เพื่อหลีกเลี่ยงการแก้ไฟล์ปลายทางแล้วข้อมูลไม่สอดคล้องกัน

## Repository Structure

| Path | Purpose |
| :--- | :--- |
| `AGENTS.md` | คำสั่งหลักสำหรับ agent ในโปรเจกต์เอกสาร |
| `CONTEXT.md` | project memory, progress tracker และ decision log |
| `instruction/project-instruction.md` | ข้อกำหนดเฉพาะของโครงการ |
| `agent/document-writer-agent.md` | role/prompt template สำหรับ agent ผู้เขียนเอกสาร |
| `agent/review-checklist.md` | checklist ตรวจคุณภาพก่อนส่งงาน |
| `source-materials/` | โฟลเดอร์สำหรับวางข้อมูลดิบ เรื่องที่สนใจ notes และ reference ก่อนให้ agent สร้างบท |
| `draft/` | ไฟล์ต้นฉบับ Markdown สำหรับแก้ไขเนื้อหา |
| `assets/images/` | รูปภาพต้นทางที่ต้องการใช้ในเอกสาร |
| `render/combined_manual.md` | ไฟล์รวมสำหรับ export ซึ่งสร้างจาก tools |
| `render/photo/` | รูปภาพที่ใช้จริงในไฟล์รวม ซึ่งสร้างหรือคัดลอกจาก tools |
| `tools/` | script สำหรับ build, render, check, review และ export |
| `mermaid-config.json` | config สำหรับ Mermaid rendering |
| `puppeteer-config.json` | config สำหรับ Chromium/Puppeteer ใน Mermaid CLI |

## Quick Start

คัดลอก template ไปยัง repository ใหม่:

```bash
cp -a document-writer-template /path/to/new-document-project
cd /path/to/new-document-project
git init
```

แก้ข้อมูลโครงการ:

```bash
vim AGENTS.md
vim CONTEXT.md
vim instruction/project-instruction.md
vim source-materials/topic-brief.md
```

ถ้ายังไม่มีโครงบท ให้เริ่มจากใส่ข้อมูลดิบ:

```bash
mkdir -p source-materials/raw-notes source-materials/references source-materials/images
vim source-materials/topic-brief.md
vim source-materials/raw-notes/notes.md
```

จากนั้นให้ agent อ่าน `source-materials/` แล้วสร้างโครงบทใน `draft/` โดยใช้คำสั่งลักษณะนี้:

```text
อ่าน AGENTS.md, CONTEXT.md, instruction/project-instruction.md และ source-materials/
จากนั้นช่วยวิเคราะห์ข้อมูลดิบ สร้าง outline 5 บท และเติม draft/chapter_*.md ให้เป็นคู่มือฉบับร่าง
```

ถ้ามีโครงบทอยู่แล้ว ให้เริ่มเขียนเนื้อหา:

```bash
vim draft/chapter_1.md
vim draft/chapter_2.md
vim draft/chapter_3.md
vim draft/chapter_4.md
vim draft/chapter_5.md
```

สร้างไฟล์รวมแบบเร็ว:

```bash
python3 tools/build_combined.py
```

Render Mermaid และ copy รูปภาพ:

```bash
python3 tools/render_all.py
```

หมายเหตุ: `render/combined_manual.md`, `render/output.docx` และไฟล์ PNG ใน `render/photo/` เป็น generated artifacts และถูก ignore ไว้ใน `.gitignore` ของ template หากต้องการ version control ไฟล์ปลายทางใน repo ใหม่ ให้ปรับ `.gitignore` ตามนโยบายของโครงการนั้น

ตรวจไฟล์ render:

```bash
python3 tools/check_render.py
```

Export เป็น DOCX:

```bash
python3 tools/export_docx.py
```

## Dependencies

Required:

- Python 3.10+
- `pandoc`
- Mermaid CLI (`mmdc`) หรือ `npx --no-install mmdc`

Optional but recommended:

- `pythainlp` สำหรับตรวจภาษาไทย
- Thai fonts เช่น Sarabun หรือ Noto Sans Thai

Install examples:

```bash
python3 -m pip install pythainlp
npm install -g @mermaid-js/mermaid-cli
```

ตรวจว่ามี command ที่จำเป็น:

```bash
python3 --version
pandoc --version
mmdc --version
```

## Workflow

1. อ่าน `AGENTS.md`, `CONTEXT.md` และ `instruction/project-instruction.md`
2. ใส่เรื่องที่สนใจและข้อมูลที่เกี่ยวข้องใน `source-materials/`
3. ให้ agent วิเคราะห์ source materials และเสนอ outline
4. ให้ agent สร้างหรือเติมไฟล์ใน `draft/`
5. วางรูปภาพใน `assets/images/`
6. ใช้ Mermaid ใน `draft/` เมื่อต้องการแผนภาพที่ render ได้
7. รัน `python3 tools/render_all.py`
8. รัน `python3 tools/check_render.py`
9. รัน `python3 tools/thai_review.py` หากเป็นเอกสารภาษาไทย
10. Export DOCX ด้วย `python3 tools/export_docx.py`
11. อัปเดต `CONTEXT.md`
12. Commit การเปลี่ยนแปลง

## Where to Put Rules

เมื่อ copy template ไปใช้กับ project ใหม่ ให้แยก RULES ตามประเภท เพื่อให้ agent อ่านและทำงานได้ถูกต้อง:

| ประเภท RULES | ใส่ที่ไหน | ใช้ทำอะไร |
| :--- | :--- | :--- |
| กฎการทำงานของ agent | `AGENTS.md` | กำหนดว่า agent ต้องอ่านอะไร แก้ไฟล์ไหนก่อน ห้ามทำอะไร และต้องตรวจอะไร |
| กฎรูปแบบเอกสาร | `instruction/project-instruction.md` | กำหนดโครงสร้างบท รูปแบบหัวข้อ caption ตาราง ภาพ Mermaid บรรณานุกรม และภาคผนวก |
| Checklist ตรวจงาน | `agent/review-checklist.md` | ใช้ตรวจคุณภาพก่อนส่งงานหรือก่อน commit |
| ความจำและ decision เฉพาะ project | `CONTEXT.md` | บันทึกความคืบหน้า ข้อตกลง การตัดสินใจ และสถานะล่าสุดของเอกสาร |
| กฎการ build/export | `README.md` | อธิบาย workflow, commands, dependencies และวิธีใช้งาน repository |
| Scope และข้อมูลตั้งต้น | `source-materials/topic-brief.md` | ระบุเรื่องที่สนใจ เป้าหมาย กลุ่มผู้อ่าน ขอบเขต ข้อมูลที่มี และข้อมูลที่ยังขาด |

สำหรับ **format เอกสาร** ให้ใส่รายละเอียดหลักใน `instruction/project-instruction.md` เช่น:

- โครงสร้างบท
- รูปแบบหัวข้อ
- การเรียงเลขภาพและตาราง
- รูปแบบ caption
- รูปแบบ Mermaid
- รูปแบบบรรณานุกรม
- ภาษาและน้ำเสียง
- เงื่อนไขภาคผนวก
- ข้อจำกัดในการ export เป็น DOCX

`AGENTS.md` ควรอ้างอิงให้ agent ปฏิบัติตาม `instruction/project-instruction.md` แทนการคัดลอกรายละเอียด format ทั้งหมดซ้ำกัน เพื่อให้แก้ rules ได้จากจุดเดียว

## Starting From Unstructured Materials

หากหัวข้อใหม่ไม่เหมือนตัวอย่างใน template และยังไม่มีโครงบท ให้เริ่มแบบนี้:

1. เขียน `source-materials/topic-brief.md`
2. ใส่ notes หรือเอกสารดิบใน `source-materials/raw-notes/`
3. ใส่แหล่งอ้างอิงใน `source-materials/references/`
4. ใส่รายการภาพหรือไฟล์ภาพใน `source-materials/images/` หรือ `assets/images/`
5. ให้ agent สร้าง outline และ map ข้อมูลดิบเข้าสู่บทต่าง ๆ

Prompt ตัวอย่าง:

```text
ใช้ข้อมูลใน source-materials/ เป็นแหล่งตั้งต้น
ช่วยสร้างโครงเอกสาร 5 บทสำหรับ {{DOCUMENT_TYPE}}
แยกข้อมูลที่มีหลักฐานจากข้อมูลที่ต้องถามเพิ่ม
จากนั้นเติม draft/chapter_1.md ถึง draft/chapter_5.md เป็นฉบับร่าง
รักษาภาษาไทยทางการ และเพิ่ม TODO เฉพาะจุดที่ข้อมูลยังไม่พอ
```

หลักการของ agent:

- ใช้ source material เป็นหลัก
- ห้ามแต่งข้อเท็จจริงที่ไม่มีในข้อมูลดิบ
- หากข้อมูลไม่พอ ให้ใส่ `TODO:` หรือ `{{PLACEHOLDER}}`
- สร้างหัวข้อให้เหมาะกับชนิดเอกสาร ไม่จำเป็นต้องเหมือน project เดิม
- ถ้าเอกสารไม่ใช่คู่มือ 5 บท สามารถปรับ structure ได้ แต่ต้องบันทึก decision ใน `CONTEXT.md`

## Command Reference

| Command | Purpose |
| :--- | :--- |
| `python3 tools/build_combined.py` | รวมไฟล์ `draft/` เป็น `render/combined_manual.md` และแทน Mermaid ด้วย path รูป |
| `python3 tools/render_all.py` | รวมเอกสาร, render Mermaid เป็น PNG, copy รูปจาก `assets/images/` |
| `python3 tools/check_render.py` | ตรวจ path รูปภาพและ missing images |
| `python3 tools/thai_review.py` | ตรวจประโยคยาวและความเสี่ยงด้านการตัดคำภาษาไทย |
| `python3 tools/export_docx.py` | export `render/combined_manual.md` เป็น `render/output.docx` |
| `git diff --check` | ตรวจ whitespace error ก่อน commit |

## Draft Authoring Rules

- ใช้ `draft/` เป็น source of truth
- ห้ามแก้ `render/combined_manual.md` โดยตรง เว้นแต่มีเหตุจำเป็น
- ถ้าแก้ `render/combined_manual.md` ต้องสะท้อนกลับไปที่ `draft/`
- รูปภาพใน `draft/` ควรใช้ path เช่น `../assets/images/<filename>`
- รูปภาพใน `render/combined_manual.md` ต้องเป็น `./photo/<filename>`
- ทุกภาพและตารางควรมี caption
- Mermaid ควรมีย่อหน้าเกริ่นนำก่อนแผนภาพ
- Mermaid ควรออกแบบให้เหมาะกับ A4 ไม่กว้างเกินไป

## Thai Document Review

ใช้ `tools/thai_review.py` เพื่อค้นหาจุดที่อาจทำให้จัดหน้า DOCX ยาก เช่น:

- ประโยคยาวเกินไป
- บรรทัดยาวเกินไป
- token ภาษาไทยที่ยาวผิดปกติ

รัน:

```bash
python3 tools/thai_review.py
```

หากติดตั้ง `pythainlp` ใน path ชั่วคราว ให้กำหนด `PYTHONPATH` เอง เช่น:

```bash
PYTHONPATH=/tmp/pythainlp_codex PYTHAINLP_DATA_DIR=/tmp/pythainlp_data python3 tools/thai_review.py
```

หลักการแก้ไข:

- แบ่งประโยคยาวเป็น 2-3 ประโยค
- แยก bullet ที่ยาวด้วยย่อหน้าต่อเนื่อง
- ใช้คำไทยที่เป็นทางการแทนคำแปลตรงจากภาษาอังกฤษ
- ไม่ใส่ zero-width space หากไม่จำเป็น เพราะดูแล Markdown ยาก

## Mermaid Review for A4

Mermaid ที่เหมาะกับ A4 ควรมีลักษณะดังนี้:

- ไม่กว้างจน Word ย่อภาพมากเกินไป
- ใช้ `<br/>` แบ่ง label ยาว
- ใช้ `subgraph` เพื่อจัดกลุ่มองค์ประกอบ
- ใช้ `flowchart TB` สำหรับขั้นตอนแนวลำดับ
- ใช้ `flowchart LR` เฉพาะกรณีที่จำนวน node ไม่มาก
- ถ้าเป็นแผนภาพราชการหรือผังองค์กรที่ต้องคงรูปแบบทางการ ให้ใช้ PNG แทน Mermaid

## Quality Checklist

ก่อนส่งงานหรือ commit ควรตรวจ:

```bash
python3 tools/render_all.py
python3 tools/check_render.py
python3 tools/thai_review.py
python3 tools/export_docx.py
git diff --check
```

ตรวจด้วยสายตา:

- โครงสร้างครบทุกบท
- หัวข้อเรียงลำดับถูกต้อง
- caption ภาพและตารางครบ
- รูปภาพไม่หาย
- เอกสาร DOCX เปิดได้
- ภาษาเป็นทางการและไม่กล่าวอ้างเกินหลักฐาน

## Common Customization

หลัง copy ไป repo ใหม่ ควรเปลี่ยน:

- `{{PROJECT_NAME}}`
- `{{ORGANIZATION_NAME}}`
- `{{DOCUMENT_TYPE}}`
- `{{FRAMEWORK_OR_STANDARD}}`
- `source-materials/topic-brief.md`
- ชื่อบทและหัวข้อย่อยใน `draft/`
- รายการไฟล์ใน `tools/build_combined.py` และ `tools/render_all.py` หากเพิ่ม/ลดบท
- ชื่อไฟล์ output ใน `tools/export_docx.py`

## Suggested First Commit

```bash
git add .
git commit -m "Initialize document writer template"
```
