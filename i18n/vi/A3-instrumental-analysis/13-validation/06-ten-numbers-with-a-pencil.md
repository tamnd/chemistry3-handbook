---
title: Mười con số và một cây bút chì
source: content/A3-instrumental-analysis/13-validation/06-ten-numbers-with-a-pencil.md
source_hash: b1feeae5
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm nhóm và hai cái chai nói được gì, và không nói được gì? Bạn tự vẽ biểu đồ. Việc này cần một tờ giấy kẻ ô và nửa giờ.

::: lab lab:vad-five-groups (Ai không may, và ai có một cái thước khác?) {kind=data data=tonic-water-groups}

**Hãy viết ra một dự đoán trước.** Nhóm nào trong năm nhóm đã lỡ tay với một chai? Những nhóm nào cao hoặc thấp với cả hai chai?

Bạn cần giấy kẻ ô, một cái thước và một máy tính bỏ túi. Các con số nằm trong thư mục `data/A3/tonic-water-groups` của cuốn sách này, và ở đây với hai chữ số thập phân, tính bằng mg/L:

| Nhóm | 1 | 2 | 3 | 4 | 5 |
| --- | --: | --: | --: | --: | --: |
| Loại nước A | 61,76 | 60,23 | 64,67 | 68,78 | 67,57 |
| Loại nước B | 60,48 | 65,52 | 63,19 | 66,09 | 67,21 |

1. **Vẽ biểu đồ.** Dùng @fig:vad-lab-chart hoặc hình vuông của chính bạn, với cùng một thang chia ở hai cạnh. Chấm năm điểm và ghi số của nhóm bên cạnh.
2. **Vẽ hai trung bình.** Đó là hai đường. Rồi vẽ đường chéo đi qua chỗ chúng cắt nhau.
3. **Nhìn trước khi tính.** Những chấm nào nằm dọc theo đường chéo? Chấm nào nằm lệch khỏi nó?
4. **Tổng và hiệu.** Tính $T$ và $D$ cho mỗi nhóm, rồi tính độ lệch chuẩn của chúng.
5. **Hai loại phân tán.** Dùng @eq:vad-two-samples.
6. **Loại thứ hai có chắc không?** Chia phương sai của các tổng cho phương sai của các hiệu. Với 4 và 4 khoảng cách tự do, riêng may rủi đã lên đến 6,4 một lần trong 20 lần.
7. **Quy tắc kinh nghiệm.** Tính xem ở 65 mg/L các phòng thí nghiệm khác nhau sẽ cách nhau bao xa (@eq:vad-horwitz), và so với một câu trả lời của một nhóm.
8. **Viết hai câu.** Câu thứ nhất nói những nhóm này cho biết được gì về hai loại nước. Câu thứ hai nói họ không cho biết được gì.

:::

::: figure fig:vad-lab-chart {fig=a3-13-lab-chart-of-two width=0.9}
Một biểu đồ trống cho mười con số.
:::

## So sánh {#sec:vad-lab-compare}

*Biểu đồ.* Nó phải trông như @fig:vad-two-bottles. Các nhóm 4 và 5 cao với cả hai loại nước, nhóm 1 thấp với cả hai, và nhóm 3 ở giữa. Nhóm 2 nằm lệch khỏi đường chéo.

*Các con số.* Các tổng là 122,24; 125,75; 127,86; 134,87 và 134,78 mg/L, và chúng phân tán 5,60. Các hiệu là 1,28; −5,29; 1,48; 2,69 và 0,36 mg/L, và chúng phân tán 3,13. Vậy độ phân tán trong một nhóm là 2,2 mg/L, và giữa các nhóm là 2,3 mg/L.

*Có chắc không?* Tỉ số các phương sai là $31{,}4/9{,}78 = 3{,}2$, nhỏ hơn 6,4. Đám mây nằm chéo như vậy có thể chỉ do may rủi.

*Quy tắc kinh nghiệm* cho 5,5 mg/L, còn một câu trả lời của một nhóm phân tán 3,2 mg/L.

*Hai câu.* Chẳng hạn: "Cả hai loại nước có khoảng 65 mg/L quinine, và một khoảng chênh đến 4 mg/L giữa chúng thì cũng không thấy được. Năm nhóm không nói được họ có khác nhau hay không, và cũng không nói được có phải tất cả cùng sai như nhau hay không."

Nửa cuối của câu ấy rất dễ quên. Cả năm nhóm dùng cùng một máy và, theo chỗ chúng tôi đọc được trong bài báo, cùng một thứ quinine cho dung dịch chuẩn. *Một sai số mà tất cả cùng mắc thì không hiện ra trong biểu đồ nhóm nào cả.* Chỉ một mẫu có hàm lượng đã biết mới tìm ra nó, và mẫu ấy không có. Bài báo có một lần thêm lượng đã biết, và tìm được $57 \pm 26$ mg/L từ hai lần đo lặp lại. Con số ấy quá thô để quyết định.

## Thay đổi một điều {#sec:vad-lab-change}

*Bỏ nhóm 2 ra* và tính lại bước 5. Độ phân tán trong một nhóm giảm xuống 0,7 mg/L, và độ phân tán giữa các nhóm là 3,0 mg/L. Bây giờ tỉ số các phương sai là 40, mà với 3 và 3 khoảng cách tự do thì may rủi lên đến 9,3 một lần trong 20 lần. Bỗng nhiên các nhóm khác nhau "chắc chắn".

Cả câu trả lời phụ thuộc vào một chấm. Bạn có được bỏ nó ra không? Chỉ khi sổ ghi chép của nhóm 2 kể về một sơ suất. Riêng kết quả thì chưa phải là lí do.

*Lập kế hoạch cho một cuộc thử tốt hơn.* Thay đổi nào cho bạn biết nhiều hơn: năm nhóm với bốn chai, hay mười nhóm với hai chai? Với câu hỏi các nhóm có khác nhau không, mười nhóm tốt hơn, vì trong con số thứ hai của @eq:vad-two-samples mỗi nhóm có một tiếng nói. Với độ phân tán trong một nhóm, bốn chai tốt hơn.

Ai đã làm bài thực hành này? Một chương trình đã tính nó. Chưa có lớp học nào vẽ biểu đồ này theo trang sách này.
