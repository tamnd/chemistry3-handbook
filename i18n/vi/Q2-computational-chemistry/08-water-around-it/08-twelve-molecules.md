---
title: Mười hai phân tử
source: content/Q2-computational-chemistry/08-water-around-it/08-twelve-molecules.md
source_hash: "5141d976"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành với số liệu có sẵn.** Bạn cần giấy kẻ ô vuông và một máy tính bỏ túi. Nó mất khoảng một giờ.

## Câu hỏi

@sec:sur-table đã so mười phân tử với giá trị đo của chúng. Hai phân tử nữa được giữ lại. *Trước khi* nhìn thấy, bạn có nói được mô hình sẽ sai bao nhiêu với chúng không?

::: lab lab:sur-ten-molecules (Mười phân tử bạn biết, hai phân tử bạn chưa biết) {kind=data data=hydration-12}

Bạn cần cái bảng ở @sec:sur-table. Mọi con số trong đó là $\Delta G_\mathrm{hyd}$ tính bằng kJ/mol, cho bước từ pha khí vào $\ce{H2O}$. Hai phân tử mới là ethane, một chất khí cháy được, và acetic acid, làm bỏng da [@njaceticacid2016]. Ở đây chúng là hai hàng số.

**Trước khi bắt đầu.** Xếp hai phân tử này vào ba loại của @sec:sur-kinds. Đoán dấu và độ lớn của mỗi sai số.

1. *Kiểm tra* ba trong mười sai số ở bảng, giá trị tính ra trừ giá trị đo.
2. *Vẽ* cả mười lên đồ thị trống ở @fig:sur-lab-graph: chiều ngang là giá trị đo, chiều đứng là sai số.
3. *Tìm* sai số trung bình, độ lớn trung bình của sai số và phân tử tệ nhất, cho mỗi loại trong ba loại.
4. *Viết một quy tắc* sửa cái hộp đầy: với mỗi loại, bạn trừ đi bao nhiêu?
5. *Dự đoán.* Hộp đầy cho +10,3 với ethane và −30,5 với acetic acid. Bằng quy tắc của bạn, hãy viết ra giá trị *đo được* mà bạn chờ đợi cho mỗi chất, kèm một khoảng.
6. **Dừng lại.** Đừng sửa các khoảng của bạn nữa. Bây giờ hãy đọc phần so sánh.
7. *Quyết định.* Bạn của bạn có một phân tử với một nhóm O-H và một vòng benzene. Bạn đưa cho cậu ấy số hiệu chỉnh nào, và nói gì về nó?

:::

::: figure fig:sur-lab-graph {fig=q2-08-lab-ten-molecules width=1}
Đồ thị trống. Dải xám là khoảng 2,5 kJ/mol mà tệp ghi làm độ không đảm bảo của hầu hết các giá trị đo.
:::

## So sánh

Hãy làm phần của mình trước.

| Loại | Sai số trung bình | Nhỏ nhất và lớn nhất |
| --- | ---: | ---: |
| không có đối tác | +1,2 | +0,4 và +2,0 |
| chỉ một phía | +2,1 | +0,5 và +4,4 |
| cả hai phía | +5,7 | +3,7 và +6,7 |

Các phân tử tệ nhất là methanol và ethanol, mỗi chất +6,7. Quy tắc theo loại trừ đi 1,2, 2,1 và 5,7.

*Ethane.* Quy tắc nói $10{,}3 - 1{,}2 = +9{,}1$ kJ/mol. Giá trị đo là +7,7 [@freesolvfile2017]. Quy tắc đã đi đúng hướng, và để lại sai số 1,4. Một khoảng rộng bằng các sai số của bốn phân tử kia sẽ chứa được sự thật, hoặc gần chứa được.

*Acetic acid.* Nó có một nhóm O-H, nên nó vừa nhận vừa cho. Quy tắc nói $-30{,}5 - 5{,}7 = -36{,}2$ kJ/mol. Giá trị đo là −28,0. Cái hộp lệch −2,5, về phía *bên kia*, và quy tắc làm nó tệ hơn, lệch 8,2. Khoảng của bạn có chứa −28,0 không? Nếu có thì bạn đã cẩn thận. Nếu không thì bạn đã học được điều mà bài thực hành này nhắm đến: ba phân tử không nói thay cho mọi phân tử có nhóm O-H. Nhóm $\ce{C=O}$ bên cạnh làm nó thành một phân tử khác.

*Người bạn.* Hãy nói cho cậu ấy sai số của hai alcohol và của benzene cùng toluene. Rồi nói rằng phân tử của cậu ấy không thuộc loại nào trong hai loại ấy, và acetic acid vừa mới đánh lừa bạn.

*Một lời nhắc.* Tệp ghi 2,5 kJ/mol làm độ không đảm bảo của cả hai giá trị đo, và con số ấy được điền vào theo mặc định. Với ethane, chỗ lệch nhỏ hơn số này. Chỉ với acetic acid thì kết luận mới chắc.
