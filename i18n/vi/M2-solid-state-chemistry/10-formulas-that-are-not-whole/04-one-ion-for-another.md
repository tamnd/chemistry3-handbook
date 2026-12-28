---
title: Ion này thay cho ion kia
source: content/M2-solid-state-chemistry/10-formulas-that-are-not-whole/04-one-ion-for-another.md
source_hash: 59213eaa
translator: agent:vi-2026-12
reviewed_by: ""
---

Từ đầu chương đến giờ, tinh thể mất ion. Bây giờ nó nhận những ion khác. Trong một tinh thể sodium chloride (natri clorua), bạn đặt một ion potassium vào một chỗ của sodium. Điện tích như nhau, nên không có gì khác phải thay đổi. Rồi bạn làm như vậy với chỗ kế tiếp, và chỗ kế tiếp nữa. Chuyện này dừng ở đâu?

## Từ muối này sang muối khác {#sec:fex-solid-solution}

Có khi nó không dừng lại chút nào. @fig:fex-ion-by-ion đi hết cả đoạn từ $\ce{NaCl}$ đến $\ce{KCl}$, mỗi lần một ion. Ở mỗi bước đều có một tinh thể với một hình mẫu.

::: figure fig:fex-ion-by-ion {fig=m2-10-ion-by-ion width=1 interactive=ion-by-ion}
Potassium chiếm chỗ của sodium. Trong hình động, bạn chọn bao nhiêu ion được thay, và bạn thấy cạnh ô mạng mà đường thẳng dự đoán.
:::

::: definition def:fex-solid-solution (Dung dịch rắn) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Dung dịch rắn** là một tinh thể duy nhất, trong đó hai hay nhiều loại nguyên tử hoặc ion chia nhau các chỗ cùng một loại, không theo trật tự nào. Thành phần của nó chọn được trong một khoảng. Nó còn gọi là tinh thể hỗn hợp.
:::

Từ "dung dịch" được chọn khéo. Trong nước muối, các ion rải ra giữa các phân tử, và bạn không nói được muối hết ở đâu và nước bắt đầu ở đâu. Trong dung dịch rắn cũng thế, từng ion một. Một đống hạt muối trộn với hạt potassium chloride (kali clorua) thì không phải dung dịch. Nó là một hỗn hợp, và mỗi hạt có ô mạng của riêng nó. Trong thiên nhiên có cả hai. Đá sylvinite chứa những mảnh lớn, tách riêng, của hai muối ấy, còn một loại muối bán cho người cần ăn ít sodium có thể là một tinh thể hỗn hợp thật sự của chúng [@wikipediasolidsolution2026].

Làm sao phân biệt chúng? Bằng tia X. Một hỗn hợp cho hai bộ vạch, còn một dung dịch rắn chỉ có một bộ, ở những vị trí mới nằm giữa (@sec:pdr-two-in-one). Bạn đã gặp chuyện này ở @sec:mse-mixed, nơi một tinh thể hỗn hợp chỉ có một bờ trong ánh sáng của nó.

Trường hợp quen thuộc nhất là một hòn đá màu xanh lục. Olivine là $\mathrm{(Mg_{1-x}Fe_x)_2SiO_4}$, và chữ $x$ có thể đi suốt từ chỉ có magnesium đến chỉ có sắt [@wikipediasolidsolution2026].

## Cạnh đi theo {#sec:fex-vegard-line}

Ion potassium lớn hơn ion sodium. Ô mạng phải nhường chỗ, và cứ thêm một ion lại nhường thêm một chút. Năm 1921, Lars Vegard so sánh cạnh của các tinh thể hỗn hợp với thành phần của chúng [@vegard1921]. Quy tắc mang tên ông nói rằng cạnh đi theo một đường thẳng.

::: law law:fex-vegard (Quy tắc Vegard) {lean="none: một kinh nghiệm có ngoại lệ, không phải một định lí"}
Cạnh của một dung dịch rắn gồm A và B có cùng hình mẫu thì gần bằng trung bình của hai cạnh, tính theo thành phần:
$$ a(x) = (1-x)\,a_\mathrm{A} + x\,a_\mathrm{B} . $$ {#eq:fex-vegard}
Ở đây $x$ là tỉ lệ của B trong số các chỗ. Đây là một quy tắc rút ra từ kinh nghiệm. Cạnh thật có thể nằm trên hoặc dưới đường thẳng.
:::

Hãy lật ngược công thức lại, và bạn có một công cụ. Đo một cạnh nằm giữa hai đầu đã biết, và nhận được thành phần:
$$ x = \frac{a - a_\mathrm{A}}{a_\mathrm{B} - a_\mathrm{A}} . $$ {#eq:fex-read-x}

Nó tốt đến đâu? @fig:fex-edges thử nó với tệp của những tinh thể có thật.

::: figure fig:fex-edges {fig=m2-10-edge-follows-mixture width=1}
Trái: cạnh của các tinh thể hỗn hợp của potassium chloride với sodium chloride và với rubidium chloride (rubiđi clorua). Phải: chúng nằm cao hơn đường thẳng bao nhiêu [@walker2004; @cod9003308; @cod9003112; @cod9009741].
:::

::: example ex:fex-vegard (Nửa này nửa kia)
*Một tinh thể hỗn hợp của sodium chloride và potassium chloride có cạnh 599,0 pm. Thành phần của nó là gì?*

*Hai đầu.* 564,0 pm cho $\ce{NaCl}$ và 628,8 pm cho $\ce{KCl}$.

*Theo đường thẳng.* $x = (599{,}0 - 564{,}0)/(628{,}8 - 564{,}0) = 35{,}0/64{,}8 = 0{,}54$.

*Sự thật.* Tệp nói 0,50 [@walker2004]. Tại $x = 0{,}50$ đường thẳng cho 596,4 pm, còn tinh thể dài hơn 2,6 pm.

*Nhìn lại.* Đường thẳng sai 0,04. Lỗi không phải ở phép *đo* cạnh, vì một sai số 0,1 pm sẽ làm $x$ đổi chưa đến 0,002. Sai số nằm trong quy tắc.
:::

Với potassium và rubidium, đường thẳng làm tốt hơn. Một tinh thể có 0,70 rubidium có cạnh 649,6 pm [@cod9009741], và đường thẳng cho 0,71. Hai ion này chênh nhau 10 phần trăm về cỡ, còn sodium và potassium chênh nhau 35 phần trăm. Các ion càng khác nhau thì bạn càng nên ít tin đường thẳng. Khi chữ số cuối cùng là quan trọng, trước hết hãy đo vài tinh thể có thành phần đã biết, và vẽ đường cong của chúng.

## Ba quy tắc cho một vị khách {#sec:fex-three-rules}

Khi nào một ion được thế chỗ một ion khác? Với *kim loại*, William Hume-Rothery đã đưa ra các quy tắc vào những năm 1920. Một quy tắc là một con số: hai cỡ chỉ nên chênh nhau nhiều nhất 15 phần trăm. Các quy tắc khác đòi cùng một hình mẫu và hoá tính gần nhau [@wikipediahumerothery2026]. Với ion, chúng tôi dùng ba câu hỏi.

1. *Khách có vừa không?* Hãy so sánh các bán kính, với cùng số hàng xóm.
2. *Điện tích có khớp không?* Nếu không, một thứ khác phải trả: một chỗ trống, hoặc một ion khác với điện tích mới.
3. *Hai đầu có cùng một hình mẫu không?* Nếu không, thì ở đâu đó giữa chúng một hình mẫu phải dừng lại.

::: figure fig:fex-who {fig=m2-10-who-can-replace-whom width=1}
Sáu cặp ion. Các cỡ là cho sáu hàng xóm [@wikipediaionicradius2026].
:::

Hãy đi qua @fig:fex-who từng dòng một. Potassium và rubidium qua được cả ba câu hỏi, và magnesium với sắt trong olivine cũng vậy. Sodium và potassium trượt câu thứ nhất, thế mà vẫn có một tinh thể hỗn hợp. Vậy con số 15 phần trăm là một lời cảnh báo chứ không phải một ranh giới. Điều mà sự không vừa ấy để lộ ra là đường bị cong trong @fig:fex-edges.

Ba dòng dưới mới là những dòng thú vị. Ở đó, vị khách có điện tích không khớp. Calcium trong muối gần cùng cỡ với sodium, nhưng thừa một điện tích, và một chỗ của sodium phải để trống (@sec:vac-calcium). Yttrium (ytri) trong zirconium dioxide (zirconi đioxit) thiếu một điện tích, và một chỗ của *oxygen* phải để trống. Đó là mục sau. Còn lithium (liti) trong nickel oxide làm một ion nickel đi từ $+2$ lên $+3$. Ở đây kim loại trả bằng điện tích của nó, như trong wüstite. Chuyện này làm một chất cách điện màu xanh lục dẫn được điện (@sec:mse-nickel-oxide).

Quy tắc đứng sau là phép cân bằng điện tích, và chỉ có vài cách để giữ được nó. *Một vị khách nhiều điện tích hơn* làm trống một chỗ của ion dương, hoặc kéo theo một ion âm nữa, hoặc một hàng xóm nhận một electron. *Một vị khách ít điện tích hơn* làm trống một chỗ của ion âm, hoặc một hàng xóm cho đi một electron. Tinh thể chọn cách nào thì không quy tắc nào nói chắc được. Hãy cân nó.

::: figure fig:fex-check-composition {fig=m2-10-check-composition width=0.8}
Một cặp muối bịa ra có cùng hình mẫu, và một tinh thể hỗn hợp.
:::

::: check chk:fex-composition
1. Hãy đọc thành phần của tinh thể hỗn hợp trong @fig:fex-check-composition bằng quy tắc Vegard.
2. Giản đồ nhiễu xạ bột của một mẫu có các vạch của $\ce{NaCl}$ và các vạch của $\ce{KCl}$, tất cả ở đúng vị trí cũ. Đó có phải là một dung dịch rắn không?
3. Một ít $\ce{MgO}$ đi vào $\ce{Al2O3}$, ở các chỗ của nhôm. Hãy nêu hai cách để giữ cân bằng điện tích.
4. Có người đọc $x = 0{,}540 \pm 0{,}002$ từ một cạnh nằm giữa sodium chloride và potassium chloride. Bạn nói gì về con số $\pm 0{,}002$ ấy?
:::
