# Source Materials

วางข้อมูลดิบหรือเรื่องที่สนใจไว้ในโฟลเดอร์นี้ เพื่อให้ agent ใช้วิเคราะห์และสร้างโครงเอกสารเป็นบทต่าง ๆ ได้เอง

ตัวอย่างไฟล์ที่ใส่ได้:

- ไฟล์ Markdown (`.md`)
- ไฟล์ข้อความ (`.txt`)
- เอกสารสรุปจากการสัมภาษณ์
- bullet notes
- technical notes
- policy หรือมาตรฐานของหน่วยงาน
- รายการรูปภาพหรือคำอธิบายภาพ
- transcript หรือ meeting notes

## วิธีจัดระเบียบที่แนะนำ

```text
source-materials/
  README.md
  topic-brief.md
  raw-notes/
    interview-notes.md
    system-overview.md
  references/
    policy-links.md
    bibliography-notes.md
  images/
    image-inventory.md
```

## ไฟล์เริ่มต้นที่ควรมี

แนะนำให้สร้าง `topic-brief.md` โดยระบุ:

- เรื่องหรือหัวข้อที่ต้องการทำเอกสาร
- หน่วยงานหรือกลุ่มผู้อ่าน
- เป้าหมายของเอกสาร
- ขอบเขตที่ต้องการให้ครอบคลุม
- ข้อมูลที่มีอยู่
- ข้อมูลที่ยังขาด
- รูปแบบเอกสารที่ต้องการ เช่น คู่มือปฏิบัติงาน รายงาน คู่มือระบบ คู่มืออบรม

agent สามารถใช้ข้อมูลในโฟลเดอร์นี้เพื่อร่าง chapter outline และเติม `draft/` ได้ โดยต้องคงข้อเท็จจริงตาม source material และแยกส่วนที่เป็นข้อสมมติฐานอย่างชัดเจน

