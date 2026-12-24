---
title: Một chiếc thang có số
source: content/I1-main-group-chemistry/02-why-salts-have-their-formulas/01-a-ladder-with-numbers.md
source_hash: 8d34fae3
translator: agent:vi-2026-12
reviewed_by: ""
---

Các ion của muối giữ nhau chặt đến đâu? Bạn muốn làm thí nghiệm này: lấy một tinh thể, kéo tất cả các ion ra cho đến khi mỗi ion trôi riêng một mình, rồi đo năng lượng. Không ai làm được. Hãy đun một tinh thể muối đến khi nó sôi: thứ bay ra là các phân tử và những cụm nhỏ, gần như không có ion đơn lẻ nào.

Vậy mà các bảng số liệu vẫn ghi 787,4 kJ/mol cho bước này, có cả một chữ số sau dấu phẩy. Làm sao người ta biết rõ đến thế một con số chưa ai từng đo?

## Năm bước và một khoảng trống {#sec:cyc-five-steps}

@fig:cyc-three-views-salt-ladder bày ra sân khấu. Bên trái là muối trên bàn của bạn. Ở giữa là các ion của nó, mỗi ion có sáu láng giềng. Bên phải là một chiếc thang: mỗi bậc là một nhóm hạt, và độ cao của bậc là enthalpy của nhóm ấy.

::: figure fig:cyc-three-views-salt-ladder {fig=i1-02-three-views-salt-ladder width=1}
Muối ăn theo ba cách nhìn: các hạt muối, các ion trong hàng của chúng, và chiếc thang từ các nguyên tố đến tinh thể. Các ion là hình vẽ, còn các độ cao thì đúng tỉ lệ.
:::

Chỗ thấp nhất là tinh thể. Kim loại natri và khí chlorine đứng cao hơn nó 411,15 kJ/mol, vì đó là lượng nhiệt toả ra khi chúng tạo thành một mol muối. Các con số trong mục này ứng với 25 °C và lấy từ cùng một bảng [@wagman1982].

Bây giờ hãy trèo lên từ các nguyên tố, mỗi lần một bước.

1. *Kim loại thành các nguyên tử riêng.* Một mol kim loại natri thành khí: +107,32 kJ.
2. *Phân tử thành nguyên tử.* Nửa mol $\ce{Cl2}$ thành một mol nguyên tử chlorine: +121,68 kJ.
3. *Một electron ra.* $\ce{Na -> Na+ + e-}$: +502,04 kJ.
4. *Một electron vào.* $\ce{Cl + e- -> Cl-}$: −354,81 kJ. Đây là bước đi xuống duy nhất.
5. *Các ion về với nhau.* $\ce{Na+ + Cl- -> NaCl(s)}$: khoảng trống ở đây.

@fig:cyc-ladder-of-salt vẽ chiếc thang đúng tỉ lệ. Sau bước 4 bạn đứng cao hơn hẳn chỗ xuất phát. Tinh thể nằm tít bên dưới. Mũi tên dài nối hai chỗ ấy là bước mà không ai làm được trong một lần, thế nhưng độ dài của nó đã được định sẵn. Hai đầu của nó đều đã biết.

::: figure fig:cyc-ladder-of-salt {fig=i1-02-ladder-of-salt width=1 interactive=salt-ladder-chooser}
Chiếc thang của một mol NaCl ở 25 °C, đúng tỉ lệ. Bốn bước đi từ các nguyên tố đến các ion ở thể khí, còn nhiệt tạo thành thì dẫn đến tinh thể. Mũi tên dài lấp khoảng trống. Số liệu: [@wagman1982].
:::

::: definition def:cyc-lattice-enthalpy (Năng lượng mạng lưới) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Năng lượng mạng lưới** $\Delta H_\mathrm{latt}$ là enthalpy phải tốn để biến một mol tinh thể thành các ion ở thể khí, cách xa nhau. Trong tập này nó luôn là một số dương.
:::

Có sách tính cùng bước ấy theo chiều ngược lại, từ các ion đến tinh thể, và viết dấu trừ. Cả hai cách đều đang được dùng, nên hãy nhìn mũi tên trước khi so hai bảng với nhau [@libretextslattice2026].

::: definition def:cyc-born-haber-cycle (Chu trình Born-Haber) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Chu trình Born-Haber** là đường đi khép kín từ các nguyên tố đến tinh thể rồi quay về: một lần đi thẳng, một lần đi vòng qua các nguyên tử và ion ở thể khí. Theo định luật Hess, hai đường có cùng một tổng, nên một bước chưa biết suy ra được từ tất cả các bước kia.
:::

::: example ex:cyc-nacl (Bước còn thiếu của muối)
Hãy đi lên theo bốn bước:
$$ \qty{107.32}{} + \qty{121.68}{} + \qty{502.04}{} - \qty{354.81}{} = \qty{376.23}{kJ/mol}. $$
Vậy các ion nằm cao hơn các nguyên tố 376,23 kJ/mol. Tinh thể nằm thấp hơn các nguyên tố 411,15. Từ tinh thể lên đến các ion là
$$ \Delta H_\mathrm{latt} = \qty{376.23}{} + \qty{411.15}{} = \qty{787.38}{kJ/mol}. $$
Độ lớn ấy có hợp lí không? P1 tìm ra 861 kJ/mol cho những điện tích điểm chỉ biết hút nhau (@ex:bon-salt). Các ion thật còn đẩy nhau một chút, nên con số thật phải thấp hơn 861 một ít.
:::

@fig:cyc-two-ways-same-height nói cùng điều đó bằng hai cầu thang. Cầu thang có bao nhiêu bậc không quan trọng. Nếu cả hai bắt đầu ở cùng một tầng và kết thúc ở cùng một tầng thì chúng lên cao như nhau.

::: figure fig:cyc-two-ways-same-height {fig=i1-02-two-ways-same-height width=0.9}
Hai cầu thang từ tinh thể lên đến các ion tự do. Cầu thang bên trái chỉ có một bước, và không ai bước được. Cầu thang bên phải có năm bước, bước nào cũng đã đo.
:::

## Ai đã đo cái gì? {#sec:cyc-who-measured}

Một chu trình chỉ tốt bằng bước kém nhất của nó. @fig:cyc-who-measured-which-step cho thấy năm con số đến từ năm góc khác nhau của phòng thí nghiệm. Nhiệt tạo thành là chuyện của nhiệt. Kim loại hoá hơi dễ hay khó thì hiện ra ở áp suất hơi của nó. Ba con số còn lại đến từ ánh sáng: một màu tách được $\ce{Cl2}$, các vạch của hơi natri, và thứ ánh sáng giật được electron thừa ra khỏi $\ce{Cl-}$.

::: figure fig:cyc-who-measured-which-step {fig=i1-02-who-measured-which-step width=1}
Năm con số và loại phép đo đứng sau mỗi con số.
:::

Không ai trong số họ đo cảnh một tinh thể bị kéo rời thành các ion. Con số cho bước ấy là con của cả năm con số kia, và nó mang sai số của cả năm. Với muối ăn, sai số nhỏ, vài phần mười kilôjun. Với các iodide thì lớn hơn: nguồn ghi enthalpy của $\ce{I-}$ là −197, không có chữ số thập phân, nên năng lượng mạng lưới của $\ce{NaI}$, 700 kJ/mol, chỉ chắc đến khoảng 3.

::: remark rem:cyc-electron-heat (Vì sao 502 mà không phải 496?)
Chương 9 của P1 dùng 495,8 kJ/mol cho electron của natri, còn ở đây là 502,0. Cả hai đều đúng. Số thứ nhất là năng lượng ở độ không tuyệt đối, đọc thẳng từ ánh sáng. Số thứ hai là enthalpy ở 25 °C. Ở đó electron tự do và ion được tính như chất khí, và hiệu của hai số là $\tfrac52 RT = \qty{6.2}{kJ/mol}$. Khi chlorine nhận electron, đúng 6,2 ấy quay về: 354,8 thay cho 348,6. Vì thế trong chiếc thang của muối nào, hai phần hiệu chỉnh cũng xoá nhau. Bạn chỉ cần nhớ đừng bao giờ trộn hai loại số trong một phép cộng.
:::

## Một chiếc thang cho mọi muối {#sec:cyc-one-ladder}

Bảng mà chúng ta dùng đã cộng sẵn bước 1 với bước 3, và bước 2 với bước 4. Nó cho enthalpy tạo thành của từng ion ở thể khí, tính từ các nguyên tố: +609,36 cho $\ce{Na+}$ và −233,13 cho $\ce{Cl-}$. Khi đó chiếc thang của bất kì muối nào gồm một kim loại M và $n$ nguyên tử halogen X chỉ còn một dòng:

$$ \Delta H_\mathrm{latt} = \Delta_\mathrm{f}H(\ce{M}^{n+}) + n\,\Delta_\mathrm{f}H(\ce{X-}) - \Delta_\mathrm{f}H(\text{tinh thể}). $$ {#eq:cyc-ladder}

Với muối ăn: $609{,}36 - 233{,}13 + 411{,}15 = 787{,}38$, như lúc trước. Đó là @eq:cyc-ladder với $n = 1$. Dưới đây là những con số bạn cần cho phần còn lại của chương. Đừng học thuộc.

| Ion ở thể khí | kJ/mol | Ion ở thể khí | kJ/mol |
| --- | --: | --- | --: |
| $\ce{Li+}$ | 685,8 | $\ce{F-}$ | −255,4 |
| $\ce{Na+}$ | 609,4 | $\ce{Cl-}$ | −233,1 |
| $\ce{K+}$ | 514,3 | $\ce{Br-}$ | −219,1 |
| $\ce{Cs+}$ | 458,0 | $\ce{I-}$ | −197 |
| $\ce{Mg^2+}$ | 2348,5 | $\ce{Ag+}$ | 1021,7 |
| $\ce{Ca^2+}$ | 1925,9 | $\ce{Tl+}$ | 777,8 |

Và đây là kết quả cho sáu muối thuộc loại đơn giản nhất.

| Muối | Nhiệt tạo thành | Năng lượng mạng lưới |
| --- | --: | --: |
| LiF | −616,0 | 1046 |
| NaF | −573,6 | 928 |
| NaCl | −411,2 | 787 |
| KCl | −436,7 | 718 |
| CsCl | −443,0 | 668 |
| CsI | −346,6 | 608 |

Hãy so hai cột ở $\ce{NaCl}$, $\ce{KCl}$ và $\ce{CsCl}$. Từ natri đến caesium, tinh thể giữ ngày càng lỏng. Nhiệt tạo thành thì đi chiều ngược lại: caesium chloride (xesi clorua) toả nhiều nhiệt nhất. @fig:cyc-three-ladders cho thấy vì sao. Caesium giữ electron của mình lỏng đến nỗi đường đi lên ngắn hơn nhiều, và chỗ tiết kiệm này lớn hơn chỗ tinh thể bị thiệt. Nếu chỉ biết nhiệt tạo thành, bạn thấy một tổng mà không thấy các phần của nó.

::: figure fig:cyc-three-ladders {fig=i1-02-three-ladders width=1}
Ba chloride trên cùng một thang đo. Với caesium, đường lên ngắn hơn và đường xuống cũng ngắn hơn. Các tinh thể dừng ở gần như cùng một độ sâu. Số liệu: [@wagman1982].
:::

## Ai trả tiền? {#sec:cyc-who-pays}

Bây giờ hãy đọc chiếc thang của muối như đọc một câu chuyện. Ba bước phải tốn, tổng cộng 731 kJ/mol. Nguyên tử chlorine nhận electron và trả lại 355 trong số đó. Nếu câu chuyện dừng ở đây, natri sẽ chẳng bao giờ cháy trong chlorine. Bước cuối cùng mới làm cho chuyện ấy xảy ra.

::: misconception mis:cyc-breaking-gives (Tinh thể vỡ thì sinh ra năng lượng)
*"Năng lượng mạng lưới được cất trong tinh thể. Khi tinh thể vỡ, nó thoát ra."* Mấy chữ *năng lượng mạng lưới* dễ gợi ra ý nghĩ này. Niềm tin rằng liên kết đứt thì sinh ra năng lượng đã có từ lâu và rất dai. Trong một cuộc khảo sát, hơn 600 sinh viên học hoá sinh và sinh lí học đã được hỏi, và ngay tên bài báo cũng gọi ý nghĩ này là "dai dẳng" [@galley2004]. Trong một nghiên cứu khác, 250 học viên được theo dõi suốt cả một khoá học về năng lượng và liên kết [@barker2000].

Hãy quay lại chiếc thang ở @sec:cyc-five-steps và nhìn @fig:cyc-breaking-costs. Nếu tinh thể vỡ mà sinh ra 787 kJ thì các ion tự do phải nằm *dưới* tinh thể. Khi ấy hạt muối nào cũng sẽ tự bay tung ra thành ion. Muối vẫn nằm yên trong lọ, vậy các ion nằm ở trên. Năng lượng toả ra khi tinh thể *hình thành*. Năng lượng mạng lưới không phải là của để dành. Nó là một món nợ, và ai muốn có các ion tự do thì phải trả.
:::

::: figure fig:cyc-breaking-costs {fig=i1-02-breaking-costs width=0.9}
Bên trái là sổ thu chi sai: các ion nằm dưới tinh thể, và sẽ chẳng có hạt muối nào nằm yên trên bàn. Bên phải là sổ thu chi theo số đo.
:::

::: figure fig:cyc-check-missing-step {fig=i1-02-check-missing-step width=0.75}
Dùng cho phần tự kiểm tra: chiếc thang của một muối, có một bước không ghi số.
:::

::: check chk:a-ladder-with-numbers
1. @fig:cyc-check-missing-step là chiếc thang của potassium bromide (kali bromua), có một bước bỏ trống. Đó là bước nào, và nó lớn bao nhiêu?
2. Bảng trong một cuốn sách khác ghi năng lượng mạng lưới của muối ăn là −787 kJ/mol. Bảng ấy có sai không?
3. Có người tìm ra một giá trị tốt hơn cho nhiệt tạo thành của $\ce{NaCl}$, sâu hơn số của chúng ta 0,3 kJ/mol. Con số nào khác của chiếc thang thay đổi theo, và theo chiều nào?
4. Trong chiếc thang, những bước nào làm thay đổi nguyên tử chlorine hoặc ion của nó, và những bước nào làm thay đổi nguyên tử natri hoặc ion của nó?
:::

Với bất kì muối nào đã có người làm ra, bạn dựng được chiếc thang từ một bảng số liệu. Nhưng câu hỏi của chương này là về một muối chưa ai làm ra. Nó không có nhiệt tạo thành nào để tra. Liệu chúng ta vẫn dựng được chiếc thang của nó chứ?
