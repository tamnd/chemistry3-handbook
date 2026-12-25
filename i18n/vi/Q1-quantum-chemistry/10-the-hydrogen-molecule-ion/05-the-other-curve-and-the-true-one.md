---
title: Đường cong kia và đường cong đúng
source: content/Q1-quantum-chemistry/10-the-hydrogen-molecule-ion/05-the-other-curve-and-the-true-one.md
source_hash: 65936d8a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hiệu đã chờ từ lâu. Hai hàm đi vào nên hai hàm đi ra, và hàm thứ hai cũng có một đường cong. Trong mục này ta vẽ nó, rồi đặt các đường cong chính xác lên trên các đường của mình. Trong tập này, không phân tử nào khác cho ta làm điều đó.

## Đường cong không có thung lũng {#sec:ion-the-other-curve}

::: figure fig:ion-both-curves {fig=q1-10-curve-that-only-rises width=1}
Cả hai trạng thái dọc theo khoảng cách. Nét liền: chính xác. Nét đứt: hai hàm giữ nguyên. Đường cong phía trên không có thung lũng, nên một ion ở trạng thái này sẽ rã ra.
:::

Một ion ở đường cong phía trên của @fig:ion-both-curves đang gặp rắc rối. Dù hai proton đứng ở đâu, đường cong cũng dốc xuống về phía ngoài. Vậy chúng bay ra xa nhau, và một trong hai mang electron theo.

Làm sao một ion lên đến đó? Nhờ ánh sáng. Electron đáp lại nhanh đến mức trong lúc ấy hai proton vẫn đứng yên, và trên giấy, ion nhảy thẳng lên trên. Ở 2 bohr, bước nhảy là 0,435 hartree, tức 11,8 eV. Đó là ánh sáng 105 nm, ở sâu trong miền tử ngoại. Nó tách ion ra, dù chỉ cần 2,65 eV đã đủ. Phần còn lại đi vào tốc độ của hai mảnh.

::: figure fig:ion-up-and-down {fig=q1-10-more-up-than-down width=0.95}
Độ dời so với nguyên tử và proton tách rời, ở 2 bohr. Bên trái: hai hàm giữ nguyên. Bên phải: chính xác. Trong cả hai trường hợp, mức trên cách vạch chuẩn xa hơn mức dưới.
:::

Bây giờ trở lại với @rem:ion-antibonding. Nó ra đời từ một phỏng đoán, nên hãy để các con số chính xác phân xử. Ở 2 bohr, mức dưới nằm *dưới* nguyên tử tự do 0,103 hartree, còn mức trên nằm *trên* nó 0,332 (@fig:ion-up-and-down). Lên gấp ba lần xuống. Nhận xét ấy đúng, và nó không chỉ là một sự tình cờ của hai hàm mà chúng ta chọn.

Dành cho ai thích nhìn thật gần: đường cong chính xác phía trên không hẳn là không có thung lũng nào. Ở gần 12,5 bohr, nó nằm thấp hơn đầu bên phải của mình 0,0017 eV. Proton ở xa làm cho nguyên tử hơi nghiêng (Chương 9), và điều đó tạo ra một lực hút. Ở trạng thái dưới cũng có lực hút này. Nó nhỏ hơn liên kết hơn một nghìn lần, và ở tỉ lệ của hình vẽ thì bạn không thấy nó.

## Phỏng đoán thiếu điều gì {#sec:ion-what-is-missing}

Đường cong chính xác từ đâu ra? Không ai viết được nó thành một công thức ngắn. Nhưng với một electron và hai tâm, phương trình sóng tách ra thành hai phương trình, mỗi phương trình một ẩn, một dọc theo các elip và một cắt ngang chúng. Øyvind Burrau giải nó năm 1927, một năm sau phương trình của Schrödinger [@burrau1927]. Chương trình trong thư mục dữ liệu của chúng tôi làm cũng phép tính ấy trong một giây (@lab:ion-the-true-curve).

| | Khoảng cách tốt nhất, pm | Độ sâu, eV |
| --- | --: | --: |
| hai hàm giữ nguyên | 131,9 | 1,76 |
| cả hai với kích thước tốt nhất | 106,0 | 2,35 |
| cũng thế, và mỗi hàm được nghiêng (ở 2 bohr) | | 2,73 |
| chính xác | 105,7 | 2,79 |

Kích thước sửa đúng khoảng cách. Độ sâu còn thiếu gì? @fig:ion-missing trả lời bằng một bản đồ.

::: figure fig:ion-missing {fig=q1-10-what-the-guess-misses width=1}
Mật độ chính xác trừ đi mật độ của tổng với kích thước tốt nhất, ở 2 bohr. Nét liền, tím đỏ: đám mây chính xác có nhiều hơn. Nét đứt, xám: nó có ít hơn.
:::

Đám mây chính xác có nhiều hơn ở *giữa* hai proton, và có ít hơn ở mỗi proton và ở phía sau nó. Các nguyên tử của chúng ta tròn, dù ta cho chúng kích thước nào. Trong phân tử thì chúng không tròn. Mỗi nguyên tử nghiêng về phía proton kia.

Từ Chương 9, bạn biết một hàm tròn học nghiêng thế nào: trộn vào một ít 2p. Ta cho mỗi nguyên tử một hàm p nằm dọc theo đường thẳng, và để nguyên lí biến phân chọn lấy bao nhiêu. Nó lấy cặp p bằng chừng một phần tám cặp s, và độ sâu lên đến 2,73 eV. *Đó là mảnh cuối cùng.* Chỗ khác với 2,79 eV chính xác là hai phần trăm, và thêm nhiều hàm nữa sẽ lấp nốt.

Vậy phỏng đoán bằng hai nguyên tử không sai về ý tưởng. Nó đã cho ta liên kết, trạng thái thứ hai và lí do. Nó có hai lỗi: sai kích thước, và không có cách nào để nghiêng. Ngày nào người ta cũng tính những phân tử lớn hơn theo cách này. Bạn bắt đầu với các hàm của nguyên tử, rồi thêm hàm cho đến khi không còn gì thay đổi (Chương 14).

## Một electron cũng giữ được carbon {#sec:ion-one-electron-bonds}

$\ce{H2+}$ là chuyện lạ có một không hai, hay một liên kết chỉ có *một* electron cũng giữ được những thứ lớn hơn? Với phần lớn các cặp nguyên tử, không có lí do nào ngăn cản điều đó. Nhưng một electron tiết kiệm được ít hơn hai electron, và phân tử thường tìm được một bạn tốt hơn trước khi có ai kịp nhìn nó.

::: figure fig:ion-carbon-one-electron {fig=q1-10-one-electron-between-carbons width=1}
Ba khoảng cách giữa hai nguyên tử carbon, cùng một tỉ lệ: một liên kết bình thường có hai electron, liên kết có một electron của năm 2024, và hai lớp than chì chỉ chạm vào nhau. Các chấm là electron của liên kết. Phần còn lại của phân tử không được vẽ.
:::

Năm 2024, một nhóm ở Sapporo công bố một tinh thể trong đó hai nguyên tử carbon được giữ bằng một electron [@shimajiri2024]. Họ bắt đầu với một phân tử có liên kết carbon-carbon vốn đã bị kéo giãn, rồi lấy đi một electron của nó. Tia X tìm thấy hai nguyên tử cách nhau 292,1 pm, ở 100 K. Một liên kết đơn bình thường dài 154 pm. Trong than chì, các lớp không dùng chung electron, và chúng cách nhau 335 pm [@handbookgraphite] (@fig:ion-carbon-one-electron). Vậy 292 pm có thể là một liên kết yếu, hoặc chỉ là hai nguyên tử bị ép sát vào nhau. Vì thế chỉ có khoảng cách thì chưa đủ. Nhóm ấy còn xem cặp nguyên tử đung đưa thế nào, qua ánh sáng mà nó tán xạ, và so với một phép tính. Theo phần tóm tắt của họ, một liên kết như vậy đã được giả định từ gần một trăm năm trước. (Chúng tôi đọc được phần tóm tắt của bài báo, chứ không đọc được chính bài báo.)

::: figure fig:ion-check-exact {fig=q1-10-check-exact width=1}
Cho câu 1 của phần tự kiểm tra. Ba đường cong của một ion, không ghi tên.
:::

::: check chk:the-other-curve-and-the-true-one
1. Trong @fig:ion-check-exact, một đường cong là chính xác, một đường thuộc về hai hàm giữ nguyên, và một đường do một người mắc lỗi vẽ ra. Đường nào là đường nào, và làm sao bạn biết mà không cần tính gì?
2. Ánh sáng nâng một ion ở 2 bohr lên đường cong phía trên. Ở đó, mức trên cao hơn hai phần tách rời 0,332 hartree. Hai mảnh cùng nhau mang đi bao nhiêu electronvolt?
3. Tổng tốt nhất của chúng ta có khoảng cách đúng đến một phần ba picômét, mà vẫn thiếu 0,44 eV. Điều đó nói gì về việc đánh giá một phỏng đoán bằng *một* con số?
4. Vì sao hai nguyên tử carbon của năm 2024 cần có một phân tử ở quanh mình, chứ không phải một ống khí loãng?
:::

Một electron, và chúng ta biết hết về nó. Chương sau thêm electron thứ hai, và cùng với nó là một cuộc tranh cãi kéo dài hàng chục năm.
