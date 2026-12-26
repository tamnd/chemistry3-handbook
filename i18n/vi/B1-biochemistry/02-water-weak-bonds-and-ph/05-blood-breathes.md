---
title: Máu biết thở
source: content/B1-biochemistry/02-water-weak-bonds-and-ph/05-blood-breathes.md
source_hash: 0808d89c
translator: agent:vi-2026-12
reviewed_by: ""
---

Không ai nín thở được lâu. Sau một lúc, người ta *phải* thở. Cái gì bảo cơ thể làm thế? Thường thì không phải vì thiếu oxygen. Đó là vì carbon dioxide dồn lại, và cơ thể nhận ra điều đó qua pH. Hơi thở là một phần trong cách máu giữ pH của mình. Chuyện ấy diễn ra thế nào đã được kể ở @sec:buf-two-doors trong *Hoá học 3.0*, Tập P2. Ở đây ta chỉ hỏi thêm một câu mới. $\mathrm{p}K_\mathrm{a}$ của hệ đệm này là 6,1, còn máu ở 7,4. Theo các quy tắc của một đơn vị, nó phải là một hệ đệm tồi. *Vì sao cơ thể tin vào nó?*

## Các con số {#sec:wat-blood-numbers}

Carbon dioxide trong nước nhận thêm một phân tử nước và cho đi một proton. Ta viết gộp cả hai việc:

$$ \ce{CO2 + H2O <=> HCO3- + H+} $$

$$ \mathrm{pH} = \qty{6.1}{} + \log \frac{[\ce{HCO3-}]}{[\ce{CO2}]} $$

Trong máu ở 37 °C có khoảng 24 mmol/L $\ce{HCO3-}$ và 1,2 mmol/L $\ce{CO2}$ tan (@sec:buf-blood-ph). Tỉ số là 20, logarit của nó là 1,3, và pH là 7,4. Dạng này nhiều gấp 20 lần dạng kia. Để nhận acid thì trông có vẻ tốt, nhưng $\ce{CO2}$ sinh ra sẽ đi đâu?

::: figure fig:wat-bottle {fig=b1-02-closed-and-open-bottle width=1}
Cùng một lượng acid đi vào hai cái chai giống nhau, chứa hệ đệm của máu. Bên trái, chai đóng kín, và carbon dioxide mới sinh ra ở lại trong chai. Bên phải, chai mở ra một thứ không khí giữ cho carbon dioxide tan ở mức 1,2 mmol/L, và carbon dioxide mới sinh ra đi mất. Tính cho 2 mmol/L acid. Một chấm là 0,4 mmol/L.
:::

::: example ex:wat-blood (Chai kín và chai mở)
Thêm 2,0 mmol/L acid vào hệ đệm của máu, một lần đóng kín và một lần để mở. Bạn được pH nào?

*Lời giải.* Lần nào cũng mất 2,0 mmol/L $\ce{HCO3-}$ và còn 22 mmol/L. Trong chai *kín*, chừng ấy $\ce{CO2}$ xuất hiện, nên có 3,2 mmol/L:

$$ \mathrm{pH} = \qty{6.1}{} + \log \frac{22}{\qty{3.2}{}} = \qty{6.94}{} $$

Trong chai *mở*, $\ce{CO2}$ mới đi mất, và vẫn còn 1,2 mmol/L:

$$ \mathrm{pH} = \qty{6.1}{} + \log \frac{22}{\qty{1.2}{}} = \qty{7.36}{} $$

*Kiểm tra.* Khi kín, tỉ số giảm từ 20 xuống 6,9, gần ba lần, và nửa đơn vị là hợp với mức ấy. Khi mở, nó giảm từ 20 xuống 18,3, tức còn 0,92 lần, và $\log 0{,}92 = -0{,}04$.
:::

Hai cái chai này là phép tính trên giấy. Không ai đậy kín một cái chai có acid và baking soda, vì khí có thể làm vỡ chai.

Chai kín mất 0,46, chai mở mất 0,04. Vẫn những phân tử ấy, nhưng khi một trong hai loại ra đi được thì chúng làm tốt gấp hơn mười lần.

## Tốt hơn thứ tốt nhất {#sec:wat-better}

Có lẽ đó chỉ là cách vá lại một lựa chọn tồi. Một hệ đệm có $\mathrm{p}K_\mathrm{a} = 7{,}4$ trong chai kín có phải vẫn tốt hơn không? Hãy cho nó mọi lợi thế: nhiều chất bằng máu có, 25,2 mmol/L, mỗi dạng một nửa. Sau 2,0 mmol/L acid, nó có 10,6 của dạng này và 14,6 của dạng kia.

$$ \mathrm{pH} = \qty{7.4}{} + \log \frac{\qty{10.6}{}}{\qty{14.6}{}} = \qty{7.26}{} $$

Hệ đệm kín tốt nhất mất 0,14, hơn ba lần so với hệ đệm mở "tồi" kia. Vậy quy tắc một đơn vị là quy tắc cho những cái bình *kín*. Hễ một dạng đến và đi được thì khoảng cách đến $\mathrm{p}K_\mathrm{a}$ không còn gây hại nữa. Nó còn có ích: ở xa phía trên $\mathrm{p}K_\mathrm{a}$ có một kho lớn $\ce{HCO3-}$ đi với một lượng $\ce{CO2}$ nhỏ và không đổi. Một bài tập sẽ để bạn tự chứng minh điều này.

## Hai bàn tay trên tỉ số {#sec:wat-two-hands}

Hãy nhìn công thức một lần nữa. Chỉ tỉ số là đáng kể, và có hai cách chỉnh nó.

::: figure fig:wat-two-ways {fig=b1-02-blood-two-ways interactive=blood-two-ways width=1}
Một cái cân, bên này là $\ce{HCO3-}$, bên kia là $\ce{CO2}$. Phổi chỉnh bên phải trong vài phút, còn thận chỉnh bên trái trong nhiều giờ và nhiều ngày. Kim đứng ở pH 7,4. Trên màn hình, bạn có thể thay đổi từng bên, thêm acid, đóng hay mở chai và đọc pH.
:::

Phổi làm nhanh. Sau 2 mmol/L acid, vẫn còn thiếu 0,04. Nếu người ấy thở sâu hơn một chút thì $\ce{CO2}$ giảm từ 1,2 xuống 1,1 mmol/L, và $22/1{,}1 = 20$ lại cho 7,4. Thận làm chậm, nhưng làm được điều mà phổi không làm được: đưa $\ce{HCO3-}$ đã mất trở lại. Và trong két của máu không chỉ có một hệ đệm này. Các protein của máu, với các histidine, cũng nhận một phần đáng kể của acid, và ta đã bỏ chúng ra ngoài phép tính.

Mấy dòng này giải thích một nguyên lí. Chúng không phải là cách đọc một tờ kết quả xét nghiệm máu. Phòng xét nghiệm đo nhiều hơn hai con số, và các số ấy có ý nghĩa gì với một người là câu hỏi dành cho bác sĩ.

::: check chk:blood-breathes
1. Trong @fig:wat-more-co2, $\ce{CO2}$ tan đã tăng từ 1,2 lên 1,5 mmol/L. pH tăng hay giảm, và bao nhiêu?
2. Vì sao pH của chai kín giảm nhiều hơn pH của chai mở?
3. Hai cơ quan nào giữ hai bên của cái cân, và cơ quan nào nhanh hơn?
4. Một cốc nước có ga để mở trên bàn. Theo thời gian, pH của nó đi lên hay đi xuống?
:::

::: figure fig:wat-more-co2 {fig=b1-02-check-more-co2 width=0.8}
Hệ đệm của máu khi có nhiều carbon dioxide tan hơn. $\ce{HCO3-}$ vẫn ở 24 mmol/L.
:::
