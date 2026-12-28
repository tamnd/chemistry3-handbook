---
title: Hai cuốn sổ
source: content/P6-statistical-thermodynamics/09-leftover-entropy/01-two-accounts.md
source_hash: a9076ec9
translator: agent:vi-2026-12
reviewed_by: ""
---

Người kế toán thấy hai tổng không khớp nhau thì dò lại từng dòng. Chúng ta cũng làm thế.

## Cuốn sổ nhiệt {#sec:lef-heats}

Entropy đi vào cùng với nhiệt thì bằng nhiệt chia cho nhiệt độ. Khi nước đá ấm lên, đó là diện tích dưới đường $C_p/T$. Ở một bước nhảy, đó là nhiệt của bước nhảy chia cho nhiệt độ của nó (@eq:low-area). Con đường từ nước đá ở gần 0 K đến hơi nước ở 25 °C có năm dòng.

::: example ex:lef-account-from-heats (Từ nước đá đến hơi nước)
1. *Nước đá ấm lên.* Diện tích dưới đường $C_p/T$ từ 0 đến 273,15 K là 37,95 J/(K mol) [@iapws2009].
2. *Nước đá nóng chảy.* Việc này tốn 6007 J/mol (@ex:why-ice):
$$ \frac{\qty{6007}{J/mol}}{\qty{273.15}{K}} = \qty{21.99}{J/(K mol)}. $$
3. *Nước ấm lên*, đến 25 °C, với nhiệt dung lấy từ [@wagman1968]:
$$ \qty{75.29}{J/(K mol)}\times\ln\frac{\qty{298.15}{K}}{\qty{273.15}{K}} = \qty{6.59}{J/(K mol)}. $$
4. *Nước thành hơi.* Ở 25 °C, việc này tốn 44,01 kJ/mol [@wagman1968]:
$$ \frac{\qty{44010}{J/mol}}{\qty{298.15}{K}} = \qty{147.61}{J/(K mol)}. $$
5. *Hơi nước bị nén lại.* Trên mặt nước ở 25 °C, hơi nước chỉ có áp suất 3,170 kPa [@iapws1992], mà cuốn sổ của ta tính cho 100 kPa. Chỗ hẹp hơn thì ít cách hơn (@law:thr-expansion):
$$ \qty{8.3145}{J/(K mol)}\times\ln\frac{\qty{3.170}{kPa}}{\qty{100}{kPa}} = \qty{-28.70}{J/(K mol)}. $$

Tổng là $37{,}95 + 21{,}99 + 6{,}59 + 147{,}61 - 28{,}70 = 185{,}44$ J/(K mol).

*Nhìn lại.* Từ nước đá thành nước chỉ có 22. Từ nước thành hơi thì gấp bảy lần. Chất khí có nhiều cách hơn hẳn mọi thứ nằm sát vào nhau.
:::

::: figure fig:lef-stairs {fig=p6-09-stairs-of-water width=1}
Lượng entropy mà nhiệt đã mang vào một mol nước, trên đường từ 0 K đến hơi nước ở 25 °C. Dòng đầu là một đường cong, các dòng khác là những bước nhảy. Cuốn sổ *bắt đầu* bằng số không ở 0 K, vì dây đốt chỉ biết những gì chính nó đã mang vào.
:::

Hãy nhìn góc dưới bên trái của @fig:lef-stairs. Ở đó, cuốn sổ bắt đầu bằng số không, và chưa có ai đo số không này. Nó là một giả thiết. Bạn hãy nhớ lấy điều đó.

## Cuốn sổ của phân tử {#sec:lef-molecule}

Cuốn sổ kia không cần dây đốt. Bạn đã lập nó ở Chương 5, với một [[partition-function|tổng thống kê]] cho mỗi loại chuyển động. Nó chỉ cần khối lượng của phân tử và các hằng số trong phổ của phân tử ấy.

::: example ex:lef-account-from-the-molecule (Từ phổ đến hơi nước)
Các phân tử hơi nước bay, quay và dao động (@ex:stp-water). Ở 25 °C và 1 bar:
$$ \qty{144.91}{} + \qty{43.77}{} + \qty{0.03}{} = \qty{188.71}{} $$
tính bằng J/(K mol). Khoảng hụt so với cuốn sổ thứ nhất là
$$ \qty{188.71}{J/(K mol)} - \qty{185.44}{J/(K mol)} = \qty{3.27}{J/(K mol)}. $$

*Nhìn lại.* Khoảng hụt chưa đến 2 % của tổng. Bạn có thể nhún vai bỏ qua. Nhưng độ không chắc chắn của cuốn sổ nhiệt chỉ chừng 0,2 J/(K mol) [@feistel2006, section 4.2]. Vậy khoảng hụt lớn gấp hơn mười lăm lần độ không chắc chắn.
:::

::: figure fig:lef-from-spectrum {fig=p6-09-steam-from-its-spectrum width=1}
Entropy của hơi nước ở 25 °C và 1 bar, chia thành ba phần. Khoảng hụt so với cuốn sổ nhiệt được vẽ ở bên dưới, theo cùng một tỉ lệ.
:::

Các bảng tính kĩ hơn về phân tử bị kéo dãn thì ghi 188,83 [@janaf1998]. Với con số này, khoảng hụt là 3,39. Chúng tôi nói "3,3 hay 3,4" cho cả hai. Năm 1974, một phép đo mới về nhiệt của nước đá cho $3{,}4 \pm 0{,}2$ [@feistel2006, section 3].

## Dòng nào có thể giấu nó? {#sec:lef-which-line}

Bây giờ hãy thật khắt khe với hai cuốn sổ. Giả sử chỉ có một dòng sai, và chính nó lấp được khoảng hụt. Khi ấy dòng đó phải sai đến mức nào?

::: figure fig:lef-which-line {fig=p6-09-which-line-could-hide-it width=1}
Mỗi con số đo được phải lệch bao nhiêu phần trăm, nếu một mình nó lấp được khoảng hụt 3,27 J/(K mol). Với áp suất, con số là độ lệch của chính áp suất.
:::

@fig:lef-which-line có các câu trả lời. Mọi nhiệt dung của nước đá đều phải thấp hơn thật 9 %. Nhiệt nóng chảy phải thấp hơn 15 %, còn nhiệt dung của nước thì 50 %. Áp suất của hơi nước phải là 4,70 kPa chứ không phải 3,17. Những sai sót cỡ ấy không thể trốn suốt chín mươi năm.

Có một dòng chỉ cần lệch 2,2 %. Đó là nhiệt biến nước thành hơi, 44,01 kJ/mol. Nó có đáng tin không? Bạn tìm được nó mà không cần dây đốt, từ cách áp suất trên mặt nước tăng lên (@eq:ice-cc). Trong bài thực hành của chương này, bạn làm việc ấy và được 44,07, tức là chỉ lệch 0,1 % (@lab:lef-two-roads-to-steam). Một dây đốt và một áp kế thì không mắc cùng một sai sót.

::: figure fig:lef-line-by-line {fig=p6-09-line-by-line width=1}
Các dòng của cuốn sổ thứ nhất: người ta đã đo cái gì, bằng gì, và mỗi dòng cho bao nhiêu J/(K mol).
:::

Còn cuốn sổ thứ hai? Nó có khối lượng của phân tử, ba hằng số quay và ba hằng số dao động. Hai bộ sưu tập phổ khớp nhau đến 0,1 % ở ba hằng số quay [@cccbdb2022; @jplwater2026], và chừng ấy chỉ làm entropy đổi chưa đến 0,01 J/(K mol). Với nitơ và oxygen, cũng phép đếm này khớp với nhiệt (@sec:stp-oxygen-spin). Vậy phép đếm không phải là kẻ bị nghi.

Còn lại một mục mà chưa ai nhìn tới. Đó là số không ở đầu bảng của @fig:lef-line-by-line.

::: check chk:lef-close-the-gap
1. Một người bạn nói: "Có lẽ họ đo nhiệt nóng chảy không tốt." Nhiệt nóng chảy phải bằng bao nhiêu thì lấp được khoảng hụt? Hãy dùng @fig:lef-check-gap.
2. Hai phòng thí nghiệm tìm được 6010 và 6002 J/mol. Cuốn sổ hơi nước của họ lệch nhau bao nhiêu?
3. Giả sử nước đá có entropy 3,3 J/(K mol) ở 0 K. Dây đốt có nhận ra điều đó không?
:::

::: figure fig:lef-check-gap {fig=p6-09-check-close-the-gap width=1}
Cho @chk:lef-close-the-gap. Cuốn sổ với dòng nóng chảy còn để trống.
:::
