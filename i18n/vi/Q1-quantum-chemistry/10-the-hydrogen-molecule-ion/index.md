---
title: Ion phân tử hydrogen
source: content/Q1-quantum-chemistry/10-the-hydrogen-molecule-ion/index.md
source_hash: 4f2c8ca7
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:ion-opening {fig=q1-10-opening-three-particles width=1}
Bên trái, một nguyên tử hydrogen. Bên phải, hai proton có chung một electron. Cả hai đám mây có cùng một tỉ lệ: mỗi đám mây 2000 chấm, rắc ngẫu nhiên theo mật độ chính xác. Các proton được vẽ to hơn thật rất nhiều.
:::

Hãy đặt hai proton cách nhau 106 pm rồi thả ra. Chúng bay ra xa nhau, vì cả hai đều mang điện dương và ở đó không có gì khác. Bây giờ hãy đưa vào một electron. Nó nhẹ hơn proton 1836 lần. Nó không thể giữ lại cái gì bằng sức nặng của mình. Thế mà cả ba ở lại với nhau, và bạn phải trả 2,65 eV để tách chúng ra trở lại.

Đó là ion phân tử hydrogen (hiđro), $\ce{H2+}$, phân tử nhỏ nhất có trên đời. Trong một ống chứa hydrogen loãng có dòng điện chạy qua, nó hình thành liên tục, khi một phân tử hydrogen mất một trong hai electron. Không cái bình nào giữ được nó lâu. Nó lấy một electron của hầu như bất cứ thứ gì nó gặp.

Với chúng ta, nó đáng giá hơn mọi chất trong bình. Nó có *một* electron, nên không có electron nào đẩy electron nào, và phương trình sóng có đáp án chính xác. Ta có thể đoán, tính, rồi tra xem phỏng đoán tốt đến đâu. Trong tập này, điều đó sẽ không bao giờ xảy ra lần nữa.

*Electron làm gì mà hai proton không cưỡng lại được?* Có lẽ bạn đã có sẵn một câu trả lời: nó ngồi ở giữa và kéo cả hai bên. Hãy giữ câu ấy lại một lúc. Nó đúng một nửa, và nửa sai của nó đã làm những nhà hoá học giỏi phải bận tâm suốt chín mươi năm.

::: figure fig:ion-three-views {fig=q1-10-three-views-ion width=1}
Một phân tử qua ba góc nhìn. Bạn có thể thấy gì: ánh sáng bước sóng ngắn làm vỡ ion, còn ánh sáng bước sóng dài hơn thì đi qua một ion lạnh. Ở đó có gì: hai proton và một đám mây. Ta viết nó thế nào: năng lượng ứng với mỗi khoảng cách của hai proton.
:::

@fig:ion-three-views có ba góc nhìn luôn đi cùng chúng ta. Phần lớn chương này diễn ra ở góc nhìn cuối. Sắp có ba đường cong, một cho toàn bộ năng lượng và một cho mỗi phần trong hai phần của nó. Câu hỏi là phần nào làm nên liên kết.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói được giữ yên các hạt nhân nghĩa là gì, và làm như thế thì bỏ qua điều gì;
- dựng hai hàm cho một phân tử từ hai nguyên tử, rồi tính độ xen phủ và năng lượng của chúng;
- đọc bản đồ của một đám mây, và nói được khi liên kết hình thành thì bao nhiêu điện tích đã dời chỗ, và dời từ đâu;
- theo dõi động năng và thế năng dọc theo khoảng cách, và kể liên kết như một câu chuyện ba bước;
- so một phỏng đoán với đáp án chính xác, và nói được còn thiếu gì, và các chuyên gia đến nay còn tranh luận điều gì.

## Bạn đã sẵn sàng chưa?

1. Hai hàm $\phi_\mathrm{A}$ và $\phi_\mathrm{B}$ đều đã chuẩn hoá. Diện tích dưới tích của chúng cho bạn biết điều gì?
2. Một electron được giữ ở một hạt nhân với −13,6 eV. Động năng và thế năng của nó lớn bao nhiêu?
3. Trong Tập P1, hai sóng của hai nguyên tử hydrogen được cộng vào nhau và trừ cho nhau. Sóng nào trong hai kết quả có nút, và nút ở đâu?
4. Một phỏng đoán cho trạng thái thấp nhất cho −14,9 eV. Một phỏng đoán khác cho −15,4 eV. Cái nào tốt hơn, và có thể có cái nào quá thấp không?

Đáp án như sau. Câu 1: diện tích ấy là độ xen phủ, một con số nằm giữa 0 cho hai người lạ và 1 cho hai anh em sinh đôi (Chương 7). Câu 2: +13,6 eV và −27,2 eV, vì ở điểm thấp nhất, năng lượng toàn phần bằng trừ động năng và bằng một nửa thế năng (Chương 1). Câu 3: hiệu có một nút ở chính giữa hai hạt nhân (@sec:waves-add-or-cancel). Câu 4: cái thứ hai tốt hơn, và không cái nào có thể nằm dưới năng lượng đúng (Chương 7). Nếu câu 4 làm bạn ngạc nhiên, hãy quay lại xem nó trước. Chương này cải thiện phỏng đoán của mình ba lần, và lần nào cũng tin vào quy tắc ấy.

## Dự đoán

Hãy lấy electron của một nguyên tử hydrogen, rồi đưa proton thứ hai đến chỗ mà liên kết tốt nhất. So sánh electron trước và sau. Năng lượng *toàn phần* của nó thấp hơn, nếu không thì đã chẳng có liên kết. Nhưng còn *động năng*: thấp hơn, cao hơn hay vẫn thế? Hãy viết ra một từ và một lí do. @sec:ion-two-costs có đáp án, và có thể bạn phải đọc nó hai lần.
