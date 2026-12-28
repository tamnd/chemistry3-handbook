---
title: Vẽ đồ thị
source: content/F5-programming-and-data-for-chemists/04-plots/index.md
source_hash: 3e7da1de
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:plt-opening {fig=f5-04-opening-two-bars width=1}
Một bảng nhỏ, vẽ hai lần. Các con số ở giữa dùng chung cho cả hai đồ thị.
:::

Hai cột đứng cạnh nhau, cột này cao gấp đôi cột kia. Các con số dưới chân chúng là 102 và 100. Có ai nói dối không?

Hãy nhìn @fig:plt-opening rồi mới trả lời. Một công ty bán chất xúc tác mới, và đồ thị bên trái nằm ngay trang đầu tờ giới thiệu. Tốc độ với chất xúc tác cũ được lấy là 100, chất mới đạt 102. Không con số nào sai, và cột nào cũng dừng đúng chỗ. Vậy mà mắt bạn vẫn bảo "nhanh gấp đôi", và bảo thế trước khi bạn kịp đọc một con số nào.

Đồ thị bên phải vẽ từ chính bảng ấy. Lần này hai cột trông như nhau, đúng như các con số nói. Người ta đã đổi cái gì? Chỉ một thứ: con số ở chỗ trục bắt đầu.

::: figure fig:plt-three-views {fig=f5-04-three-views-plot width=1}
Từ cái cốc đến tờ giấy. Ánh đèn biến phẩm màu xanh thành một chất không màu. Mười hai số đo là bịa ra.
:::

Trong chương này bạn sẽ còn gặp lại một cốc nước pha phẩm màu xanh, phai dần dưới ánh đèn (@fig:plt-three-views). Bạn nhìn thấy màu xanh nhạt đi, nhưng không gửi được cảnh ấy cho đồng nghiệp. Vì thế bạn ghi lại các con số, rồi từ các con số vẽ ra đồ thị. Ở mỗi bước đều có một điều được chọn. Người chọn là bạn, hoặc là một chương trình đã không hỏi bạn. Đồ thị không phải là ảnh chụp cái cốc. Nó là một quy tắc biến con số thành chiều dài, vị trí và màu sắc, và cả ba thứ ấy đều có thể bị đọc sai.

Chúng ta sẽ tự viết quy tắc này. Nó dài một dòng. Quanh nó, ta dựng một chương trình nhỏ biết vẽ. Rồi với mỗi lựa chọn trong đó, ta hỏi: ai đã chọn, và mắt người sẽ hiểu ra sao?

## Mục tiêu

Sau chương này bạn có thể:

- viết quy tắc đưa một con số đến một vị trí trên trang giấy, và quy tắc đi ngược lại;
- chọn vạch chia cho bất kì khoảng số nào;
- quyết định khi nào dùng cột, điểm hay đường, và vẽ ra từng số đo khi chỉ có ít số đo;
- nói được cái vạch nhỏ ở chỗ trung bình có nghĩa gì, và từ chối cái vạch không có lời giải thích;
- chọn những màu mà mắt người khác, hay một bản in đen trắng, vẫn phân biệt được.

## Bạn đã sẵn sàng chưa?

1. Một đường thẳng đi qua hai điểm (0, 60) và (60, 460). Tại 24 nó ở đâu?
2. Năm số đo là 9, 9, 10, 11 và 11. Trung bình và độ lệch chuẩn của chúng là bao nhiêu?
3. Bạn lấy 16 số đo thay vì 4. Độ không đảm bảo đo chuẩn của trung bình thay đổi thế nào?
4. Dòng này làm gì: `for i := range list { fmt.Println(i, list[i]) }`?

Đây là đáp án. Câu 1: đường thẳng lên 400 trong 60 bước, nên tại 24 nó đã tới $60 + 24 \times 400/60 = 220$. Câu 2: trung bình là 10 và độ lệch chuẩn là 1,0 (@def:sca-standard-deviation). Câu 3: nó còn một nửa, vì nó giảm theo căn bậc hai của số lần đo (@law:sca-mean-of-many). Câu 4: vòng lặp đi qua slice và in ra từng vị trí cùng với thứ nằm ở đó (@sec:hlo-round).

## Dự đoán

Hai nhóm, mỗi nhóm có tám số đo. Cả hai có trung bình 10 mg, và cả hai có độ lệch chuẩn 2,0 mg. Có người vẽ các số đo thành những vòng tròn nhỏ phía trên tên của hai nhóm. Hai đám vòng tròn ấy có giống nhau không? Hãy phác ra điều bạn dự đoán, và ghi lại bạn chắc đến mức nào. Ta sẽ trở lại chuyện này ở @sec:plt-few.
