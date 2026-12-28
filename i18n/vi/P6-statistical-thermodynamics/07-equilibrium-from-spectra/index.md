---
title: Tính cân bằng từ phổ
source: content/P6-statistical-thermodynamics/07-equilibrium-from-spectra/index.md
source_hash: 7e4a4a41
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là một câu đố với các chữ cái. Bạn có 100 tấm thẻ mang chữ HH và 100 tấm thẻ mang chữ DD. Bạn cắt đôi từng tấm, để mỗi nửa có một chữ. Rồi bạn xáo 400 nửa ấy lên, nhắm mắt mà dán chúng lại thành từng cặp. Bây giờ có bao nhiêu tấm thẻ mang chữ HD?

::: figure fig:keq-opening {fig=p6-07-opening-cut-cards width=1}
Các thẻ HH và các thẻ DD được cắt đôi, xáo lên, rồi dán thành từng cặp. Trong 200 tấm thẻ mới, bao nhiêu tấm mang chữ HD?
:::

Bây giờ làm như thế với các chất khí. Hydrogen nhẹ $\ce{H2}$ và hydrogen nặng $\ce{D2}$ trao đổi được nguyên tử, và khi ấy xuất hiện một chất khí gồm các phân tử $\ce{HD}$. Vào những năm 1930, các nhà hoá học đã đo xem có bao nhiêu khí ấy khi không còn gì thay đổi nữa. Chất khí cho gần đúng con số của các tấm thẻ, nhưng không bằng. Ai đúng, thẻ hay khí?

Câu trả lời gom lại tất cả những gì bạn đã dựng nên trong tập này. Bạn sẽ lấy ba khối lượng và vài con số do ánh sáng cho biết. Bạn sẽ tính một hằng số cân bằng bằng bút chì, rồi đặt nó bên cạnh một con số đo được với chất khí trong bình. Để tính, không cần nhiệt, cũng chẳng cần khí.

Các chất khí của chương này là việc của những người được đào tạo, trong phòng thí nghiệm. Chúng ta chỉ làm việc với chúng trên giấy.

::: figure fig:keq-three-views {fig=p6-07-three-views-hd width=1}
Một phản ứng, ba cách nhìn. Trái: một hỗn hợp khí không còn thay đổi nữa. Giữa: các phân tử đã đổi bạn. Phải: các mức của các phân tử, tất cả tính từ cùng một cái sàn.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- nói vì sao những tấm thẻ cắt đôi cho hằng số bằng 4, và số 2 nằm ẩn ở đâu trong đó;
- đặt cái thang của hai phân tử khác nhau lên cùng một cái sàn, và viết hằng số cân bằng thành tỉ số giữa các trạng thái mở;
- tính hằng số của $\ce{H2 + D2 <=> 2 HD}$ bằng bút chì, và nói khối lượng, chuyển động quay, dao động và cái sàn tác động thế nào đến nó;
- làm như thế cho hydrogen iodide và cho iodine tách thành nguyên tử, rồi so với các phép đo;
- nói vì sao phân tử nóng thì tách ra, dù cái giá cao đến thế;
- nói một hằng số tính ra tốt đến mức nào, trước khi dùng nó.

## Bạn đã sẵn sàng chưa?

1. Với hỗn hợp nào thì $\Delta G$ bằng không, và làm sao tìm $K$ từ $\Delta G^\circ$?
2. Cái tổng $q$ của một phân tử đếm những gì?
3. Một chất khí có $N$ phân tử có cái tổng $Q$. Làm sao tìm nó từ $q$?
4. Vì sao ta chia chuyển động quay của $\ce{H2}$ cho hai, mà với $\ce{HD}$ thì không?
5. Một liên kết không bao giờ đứng yên. Phần năng lượng mà nó không thể cho đi có tên là gì?

Các câu trả lời là: với hỗn hợp đã cân bằng, và $\Delta G^\circ = -RT\ln K$ (@eq:ext-rule). Nó đếm các trạng thái đang mở ở nhiệt độ này (@def:prt-q). $Q = q^N/N!$, vì các phân tử không có tên (@law:mon-no-names). Nửa vòng quay đưa $\ce{H2}$ về trùng với chính nó, nên mỗi vị trí đã bị đếm hai lần (@law:stp-symmetry). Đó là năng lượng điểm không (@def:vib-zero-point-energy).

## Dự đoán

Hãy nghĩ đến những số phân tử $\ce{H2}$ và $\ce{D2}$ bằng nhau ở 83 K, có vô vàn thời gian để trao đổi nguyên tử. Chất khí sẽ có nhiều $\ce{HD}$ hơn các tấm thẻ, ít hơn, hay bằng? Hãy viết lựa chọn của bạn kèm một lí do. Rồi làm lại một lần nữa cho 2000 K.
