# Review Checklist

## Structure

- [ ] ครบ 5 บทหลัก
- [ ] มีบรรณานุกรมรวม
- [ ] มีภาคผนวกตามความจำเป็น
- [ ] หัวข้อ H1/H2/H3 เรียงลำดับถูกต้อง

## Language

- [ ] ภาษาไทยเป็นทางการ
- [ ] ไม่มีภาษาพูด
- [ ] ไม่มีคำกล่าวอ้างเกินหลักฐาน
- [ ] ประโยคยาวถูกแบ่งให้เหมาะกับ DOCX
- [ ] คำอังกฤษที่จำเป็นมีบริบทหรือคำอธิบาย

## Figures and Tables

- [ ] ตารางมี caption
- [ ] รูปภาพมี caption
- [ ] Mermaid มีเกริ่นนำก่อนแผนภาพ
- [ ] Mermaid เหมาะกับ A4
- [ ] รูปภาพใน render ใช้ `./photo/<filename>`

## References

- [ ] Citation ในเนื้อหาสอดคล้องกับ bibliography
- [ ] Bibliography อยู่ในไฟล์รวม
- [ ] รูปแบบบรรณานุกรมตรงมาตรฐานที่กำหนด

## Build Checks

- [ ] `python3 tools/build_combined.py`
- [ ] `python3 tools/render_all.py` หากมี Mermaid
- [ ] `python3 tools/check_render.py`
- [ ] `python3 tools/thai_review.py`
- [ ] Export DOCX สำเร็จ
- [ ] `git diff --check`

