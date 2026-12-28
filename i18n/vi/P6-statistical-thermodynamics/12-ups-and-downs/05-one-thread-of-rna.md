---
title: Một sợi RNA
source: content/P6-statistical-thermodynamics/12-ups-and-downs/05-one-thread-of-rna.md
source_hash: 19d0bf59
translator: agent:vi-2026-12
reviewed_by: ""
---

Có thể đo công cho một phân tử không? Năm 2002, một nhóm báo rằng họ đã làm được. Họ mở đi mở lại một phân tử RNA duy nhất, lúc chậm lúc nhanh, rồi lấy trung bình của các thừa số. Kết quả lệch chưa đến nửa $kT$ so với giá trị tốt nhất tìm theo cách khác [@liphardt2002].

## Làm sao cầm được một phân tử {#sec:ups-how-to-hold}

Một sợi RNA có thể gập lại trên chính mình. Hai nửa của nó nằm cạnh nhau và giữ nhau bằng các liên kết hydrogen, như hai bên của một cái khoá kéo. Ở B3 bạn sẽ gặp nó với cái tên *kẹp tóc*. Kéo ở hai đầu, và đến một lực nào đó thì khoá kéo mở ra, từ miệng cho đến chỗ quành.

::: figure fig:ups-rna {fig=p6-12-rna-opens width=1}
Một cái kẹp tóc RNA bị kéo: đóng, mở một nửa và mở hẳn. Số cặp trong hình không phải là số cặp của sợi thật.
:::

Ngón tay thì to quá. Vì vậy, ở mỗi đầu sợi người ta buộc một tay cầm dài, làm bằng một sợi kép gồm DNA và RNA [@collin2005]. Mỗi tay cầm kết thúc ở một hạt cườm bé tí, và tiêu điểm của một chùm sáng laser giữ hạt cườm ấy. Ánh sáng làm việc như một lò xo mềm: hạt cườm càng xa tiêu điểm thì càng bị kéo về mạnh [@wikipediaopticaltweezers2026]. Vậy vị trí của hạt cườm cho biết lực. Lực ấy cỡ vài phần nghìn tỉ niutơn.

Lực nhân với quãng đường là công. @fig:ups-loop cho thấy dạng của một đường cong như thế. Khi sợi còn đóng, các tay cầm dãn ra và lực leo lên. Rồi khoá kéo mở, sợi bỗng dài ra, và lực tụt xuống một chút. Trên đường về, nó đóng lại ở một lực *thấp hơn*. Diện tích giữa hai đường cong là hao phí.

::: figure fig:ups-loop {fig=p6-12-force-and-length width=1}
Lực theo chiều dài, cho một lần mở và một lần đóng. Các đường cong được *vẽ* cho trang này. Chúng cho thấy hình dạng, và không phải là kết quả đo.
:::

## Sáu dòng, một con số {#sec:ups-six-rows}

Năm 2005, ba người trong nhóm ấy cùng ba người khác công bố các con số cho một cái kẹp tóc khác [@collin2005]. Họ kéo nó với ba tốc độ, tất cả 1210 lần. Ta hãy đọc bảng. Công ở đây là công giữa hai chiều dài cố định, cách nhau 25 nm, ở 25 °C.

| Lực tăng | Số lần kéo | Mở: trung bình và độ phân tán | Đóng: trung bình và độ phân tán | $\Delta A$ tốt nhất |
| -------------: | ----: | -----------------------: | -----------------------: | --------------: |
| 1,5 pN/s | 130 | 110,9 và 2,35 | 108,7 và 2,21 | 110,0 ± 0,2 |
| 7,5 pN/s | 380 | 113,8 và 2,63 | 106,6 và 2,84 | 110,3 ± 0,5 |
| 20 pN/s | 700 | 115,7 và 3,2 | 104,1 và 3,5 | 110,2 ± 0,6 |

Table: Công tính bằng $kT$. Khi đóng, đó là phần công mà máy *lấy lại được*.

Hãy đọc cột công thứ nhất từ trên xuống. Kéo càng nhanh thì càng tốn. Khi đóng lại thì lấy về được ngày càng ít. Giữa hai bên có một con số không bận tâm đến tốc độ. Đó là năng lượng tự do. (Các tác giả viết $\Delta G$. Với một sợi trong nước, hai đại lượng ấy chỉ khác nhau một chút xíu.)

Các con số tốt nhất của họ đến từ cả hai chiều cùng lúc, nhờ một quy tắc mà ở đây chúng tôi không suy ra. Bạn có tìm được cũng con số ấy từ *một* chiều, bằng @eq:ups-bell không? Các tác giả nói rằng các cột của công khớp được với những quả chuông. Hãy lấy dòng thứ ba:
$$ \qty{115.7}{} - \tfrac12\times\qty{3.2}{}^2 = \qty{115.7}{} - \qty{5.1}{} = \qty{110.6}{}. $$
Từ những lần kéo trung bình hao phí hơn 5 $kT$, bạn được một con số chỉ lệch 0,4 $kT$. Các dòng kia bạn tự làm trong @lab:ups-six-rows.

Con số ấy nghĩa là gì? 110,3 $kT$ là 454 pN nm. Chia cho 25 nm, bạn được lực trung bình là 18 pN. Phần lớn công đi vào các tay cầm và vào việc kéo dãn sợi đã mở. Các tác giả trừ đi 23,8 và 23,7 $kT$ cho những việc ấy, và còn lại 62,8 $kT$, tức là 156 kJ/mol, cho chính cái khoá kéo. Một chương trình dự đoán năng lượng của chỗ gập từ các chữ cái của nó cho 159 kJ/mol, với nước hơi mặn hơn một chút.

::: figure fig:ups-law-one-many {fig=p6-12-law-for-one-and-for-many width=1}
Định luật thứ hai nói gì. Với một lần kéo, nó chỉ đặt giá cho sự may mắn. Với trung bình của nhiều lần kéo, nó cấm mọi giá trị nhỏ hơn $\Delta A$.
:::

## Cần kéo bao nhiêu lần? {#sec:ups-how-many}

Nếu là quả chuông thì công thức chỉ cần một trung bình và một độ phân tán. Nếu không phải quả chuông thì chỉ còn trung bình của các thừa số, mà nó sống nhờ những lần kéo hiếm. Bạn cần bao nhiêu lần? Chúng tôi cho một chương trình rút những lần kéo giả từ một quả chuông, rồi hỏi kết quả cách giá trị đúng bao xa.

| Hao phí trung bình | 10 lần kéo | 100 lần kéo | 1000 lần kéo | 10 000 lần kéo |
| ---------: | ----: | ----: | ----: | ----: |
| 1 $kT$ | 0,62 | 0,23 | 0,08 | 0,03 |
| 3 $kT$ | 1,5 | 0,72 | 0,33 | 0,15 |
| 5 $kT$ | 2,6 | 1,3 | 0,68 | 0,37 |
| 10 $kT$ | 5,7 | 3,2 | 1,9 | 1,2 |

Table: Sai số thường gặp của $\Delta A$ lấy từ trung bình của các thừa số, tính bằng $kT$. Kết quả tính toán.

::: figure fig:ups-how-many {fig=p6-12-how-many-pulls width=1}
Sai số của trung bình các thừa số theo số lần kéo, với hao phí trung bình 1, 3 và 5 $kT$. Đây là những lần kéo giả của một chương trình, rút từ các quả chuông.
:::

Vậy đẳng thức đúng ở mọi tốc độ, nhưng nó chỉ *có ích* khi hao phí là vài $kT$. Sợi thứ hai trong bài báo cho thấy điều ấy. Nó to hơn, và mở nó thì trung bình hao phí 37 $kT$. Ở đó các cột không phải là quả chuông. Quy tắc cho quả chuông cho 127,5 $kT$ khi mở, còn giá trị tốt nhất là 154,1. Lệch như thế không phải là ít. Một công thức có điều kiện sẽ sai khi điều kiện của nó sai.

Đây là câu trả lời cho câu hỏi ở trang đầu. Có những lần kéo tốn ít hơn $\Delta A$, và không ai phá định luật nào cả. Định luật của P3 xưa nay vẫn nói về đám đông. Với một sợi, nó đúng cho trung bình, và thay cho chữ "không bao giờ" thì nó có một bảng giá.

::: check chk:ups-faster-still
Có người kéo cũng sợi ấy nhanh hơn nhiều, và khi mở thì trung bình hao phí 12 $kT$. Hãy coi công là một quả chuông. *(a)* Công trung bình và độ phân tán là bao nhiêu? *(b)* Người ấy có 100 lần kéo và lấy trung bình của các thừa số. Kết quả thường sẽ cao quá hay thấp quá? *(c)* Hãy kể hai điều mà người ấy có thể làm tốt hơn.
:::
