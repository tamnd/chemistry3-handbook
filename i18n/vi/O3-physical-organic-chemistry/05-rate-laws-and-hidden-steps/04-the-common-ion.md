---
title: Ion chung
source: content/O3-physical-organic-chemistry/05-rate-laws-and-hidden-steps/04-the-common-ion.md
source_hash: a4af514d
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ đến lời nhắn kia: một phản ứng tự làm mình chậm lại. Đây là nửa đầu của câu trả lời cho câu hỏi trong phần Dự đoán.

## Cation ở ngã ba {#sec:hid-fork}

Trong một phản ứng SN1, liên kết với nhóm rời mở ra trước, và trong chốc lát có một cation (@def:sub-sn1). Trong sách, sau đó nó gặp dung môi. Nhưng hãy nhìn vào cái bình. Dung môi không phải là chất tham gia duy nhất. Chloride vừa rời đi vẫn còn ở đó, và mọi chloride của những phân tử trước cũng vậy. Một cation không biết một chloride từ đâu đến.

::: figure fig:hid-common-ion-in-the-flask {fig=o3-05-common-ion-in-the-flask width=1}
Một cation đứng giữa dung môi và các chloride. Một đường dẫn tiếp đến sản phẩm, còn đường kia dẫn về điểm xuất phát.
:::

Vậy cation trong @fig:hid-common-ion-in-the-flask đứng ở một ngã ba:
$$ \ce{RCl <=>[k_1][k_{-1}] R+ + Cl-}, \qquad \ce{R+} \overset{k_2}{\longrightarrow} \text{sản phẩm}. $$ {#eq:hid-fork}

Sản phẩm đến từ dung môi. Có nhiều dung môi đến mức $k_2$ đã chứa sẵn lượng của nó, nên $k_2$ là một con số tính theo mỗi giây. Đường về thì cần một chloride, và dòng của nó là $k_{-1}[\ce{R+}][\ce{Cl-}]$. *Càng nhiều chloride thì càng nhiều cation về nhà.*

::: definition def:hid-common-ion (Ion chung) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
*Ion chung* là một ion từ bên ngoài giống hệt nhóm rời. Nếu nó làm phản ứng chậm lại vì nó đưa cation tự do trở về, ta gọi đó là *cái phanh của ion chung*. Trong các bài báo, điều này có tên là **sự giảm tốc độ do ion chung** (tiếng Anh: *common ion rate depression*).
:::

## Cái phanh mạnh đến đâu? {#sec:hid-the-brake}

::: derivation der:hid-brake (Phương trình của cái phanh) {lean="none: trạng thái dừng của một chất ẩn, mọi bước đều có trên trang này"}
*Một.* Cation là một chất ẩn: nó được tạo ra chậm và ra đi nhanh. Vậy ta được phép dùng trạng thái dừng (@def:nev-steady-state). Phần tạo ra bằng phần ra đi:
$$ k_1[\ce{RCl}] = k_{-1}[\ce{R+}][\ce{Cl-}] + k_2[\ce{R+}]. $$

*Hai.* Giải ra chất ẩn: $[\ce{R+}] = k_1[\ce{RCl}]/(k_2 + k_{-1}[\ce{Cl-}])$.

*Ba.* Sản phẩm đến với tốc độ $k_2[\ce{R+}]$. Hãy chia cho $[\ce{RCl}]$, rồi chia cả tử lẫn mẫu cho $k_2$:
$$ k_\mathrm{obs} = \frac{k_1}{1 + k_{-1}[\ce{Cl-}]/k_2}. $$

*Bốn.* Hãy thử hai đầu. Không có chloride thì ta có $k_1$: cation nào cũng đi tiếp, và chỉ việc mở ra quyết định tốc độ. Khi có nhiều chloride, phương trình tiến đến $k_1k_2/(k_{-1}[\ce{Cl-}])$: bậc trừ một theo chloride. Đó là trường hợp cân bằng nhanh đứng trước giai đoạn sau.
:::

::: theorem thm:hid-brake (Cái phanh của ion chung) {lean="none: suy ra trên chính trang này từ trạng thái dừng"}
Một hợp chất RX mở ra thành một cation tự do với hằng số $k_1$. Cation quay về với $k_{-1}[\mathrm{X}^-]$ và đi tiếp với $k_2$. Khi ấy
$$ k_\mathrm{obs} = \frac{k_1}{1 + k_{-1}[\mathrm{X}^-]/k_2}. $$ {#eq:hid-brake}
Tốc độ bằng một nửa $k_1$ khi $[\mathrm{X}^-] = k_2/k_{-1}$.
:::

Cái phanh không hỏi RX mở ra nhanh thế nào. Chỉ ngã ba là quan trọng: cation háo hức với chloride đến đâu, và háo hức với dung môi đến đâu? Hai con số này có thể tìm được mà không cần phản ứng SN1 nào. H. Mayr và nhóm của ông đã đo xem nhiều cation gặp nhiều chất tham gia nhanh thế nào. Từ ba con số, ta có hằng số cho một cặp [@mayrdatabase2026]. Chương 10 kể cách làm. Ở đây ta chỉ lấy kết quả, cùng lời cảnh báo của nó: một hằng số tính ra như vậy có thể sai đến hai lần, và trong vài trường hợp sai đến mười lần hay hơn nữa.

::: example ex:hid-chloride (Bao nhiêu muối thì tốc độ còn một nửa?)
Hãy lấy một cation có hai nhóm *p*-methoxyphenyl, $\ce{(CH3OC6H4)2CH+}$, trong ethanol 80 % ở 20 °C. Các hằng số tính ra là $\qty{4.8e5}{s^{-1}}$ với dung môi và $\qty{6.3e7}{L/(mol s)}$ với chloride. Nồng độ chloride nào làm tốc độ còn một nửa? Ở 0,050 mol/L thì còn lại bao nhiêu?

*Lời giải.* Muốn tốc độ còn một nửa thì cần $k_2/k_{-1} = 4{,}8\times 10^5/(6{,}3\times 10^7) = 0{,}0076$ mol/L. Ở 0,050 mol/L, tỉ số $k_{-1}[\ce{Cl-}]/k_2$ bằng $0{,}050/0{,}0076 = 6{,}6$. Vậy còn lại $1/(1 + 6{,}6) = 13$ % tốc độ.

*Kiểm tra.* 0,0076 mol/L là chưa đến nửa gam muối ăn trong một lít. Nếu là nước canh thì ta thấy nhạt. Với cation này, đó là một bức tường. Hai hằng số đến từ một quy tắc chứ không đến từ phản ứng này, nên hãy đọc kết quả là "khoảng 0,01 mol/L, có thể là 0,004 hay 0,015".
:::

Chloride ứng với cation này là một chất dành cho phòng thí nghiệm có người được đào tạo. Chúng tôi không tìm thấy mục nào về mối nguy của nó. Người bà con nhỏ hơn của nó, có một vòng như thế, là 4-methoxybenzyl chloride; chất này gây bỏng da và làm tổn thương mắt nặng [@pubchemmethoxybenzylchloride2026]. Không chỗ nào trong chương này cần đến nó: ta làm việc trên giấy.

::: figure fig:hid-brake-by-chloride {fig=o3-05-brake-by-chloride width=1 interactive=brake-slider}
Còn lại bao nhiêu tốc độ khi chloride có mặt ngay từ đầu. Tính ra cho ethanol 80 % ở 20 °C từ các con số của cơ sở dữ liệu về khả năng phản ứng [@mayrdatabase2026].
:::

## Sản phẩm làm cái phanh {#sec:hid-own-brake}

Bạn không cần muối cũng thấy được điều này. Phản ứng tự làm ra chloride. Lúc đầu chưa có chút nào, và phản ứng chạy tự do. Lúc cuối, toàn bộ chloride của chất đầu bơi trong bình, và cái phanh đã siết.

::: figure fig:hid-product-as-a-brake {fig=o3-05-product-as-a-brake width=1}
Phần còn lại của 0,020 mol/L hợp chất chloride ở @ex:hid-chloride, vẽ theo $k_1t$. Đường nét đứt là một lần chạy bậc một bình thường. Tính ra.
:::

Một lần chạy bậc một bình thường cần $k_1t = 0{,}69$ cho nửa đầu. Có cái phanh thì cần 1,20. Để đi hết 90 %, các con số là 2,3 và 6,0. Trên thang logarit, các điểm không nằm trên một đường thẳng: chúng cong lên trên. Nhiều nhà hoá học đã thấy chỗ cong này rồi đổ lỗi cho cái nhiệt kế.

Làm sao phân biệt một cái phanh với một lần chạy hỏng? Hãy nhìn độ dốc *đầu tiên*. Nó bằng $k_1$, dù có cái phanh hay không. Rồi hãy làm lần chạy thứ hai với chloride có sẵn trong bình từ đầu. Nếu có cái phanh thì độ dốc đầu của lần này nhỏ hơn. Một cái nhiệt kế hỏng thì chẳng quan tâm đến muối.

## Thí nghiệm đối chứng: một muối khác {#sec:hid-control}

Bây giờ hãy làm kẻ thù của chính mình. Bạn đã thêm muối ăn, và phản ứng chậm lại. Có phải tại *chloride* không? Bạn cũng đã thêm ion sodium, và bạn đã làm chất lỏng mặn hơn. Các ion trong chất lỏng có thể giúp một liên kết mở ra thành ion, hoặc cản trở nó, mà không tham gia vào phản ứng. Vậy cần một lần chạy thứ hai, với một muối có anion không phải là chất tham gia đối với cation. Ta gọi nó là muối Z.

::: figure fig:hid-another-salt {fig=o3-05-another-salt-no-brake width=1}
Mô hình. Các độ dốc đầu với hai muối. Muối Z, có anion không bắt được cation, làm phản ứng nhanh hơn một chút. Chloride làm nó chậm hơn.
:::

Trong @fig:hid-another-salt, muối Z làm tốc độ tăng vài phần trăm, và đó là chuyện thường: chất lỏng mặn hơn thì giữ các ion tốt hơn. Vậy phép so sánh công bằng không phải là "chloride với không có gì". Nó là chloride với cùng một lượng Z. Tốt hơn nữa, hãy giữ *tổng* các muối bằng nhau trong mọi lần chạy, và chỉ đổi muối này lấy muối kia. Khi ấy chất lỏng vẫn mặn như nhau, và chỉ có chất tham gia thay đổi.

## Khi không có gì chậm lại {#sec:hid-no-brake}

Đây là nửa sau của câu trả lời. Bạn thêm chloride, bạn làm đối chứng, và không có gì xảy ra. Vậy là không có cation nào sao?

::: figure fig:hid-when-nothing-slows {fig=o3-05-when-nothing-slows width=1}
Hai cách đọc một kết quả. Bên trái, không có cation tự do nào. Bên phải thì có, nhưng dung môi lấy nó trước khi một chloride kịp đi qua.
:::

Hãy tính, cho bốn cation khác nhau ở chỗ các nhóm của chúng giúp chúng tốt đến đâu. Mọi con số là cho ethanol 80 % ở 20 °C và đến từ chính quy tắc ấy.

| Cation có hai vòng | Với dung môi, mỗi giây | Chloride để còn nửa tốc độ, mol/L | Tốc độ còn lại ở 0,050 mol/L |
| --- | --- | --- | --- |
| hai vòng dihydrobenzofuran | $3{,}3\times 10^4$ | 0,0035 | 6 % |
| có hai nhóm *p*-methoxy | $4{,}8\times 10^5$ | 0,0076 | 13 % |
| có hai nhóm *p*-methyl | $5{,}8\times 10^8$ | 0,061 | 55 % |
| diphenylmethyl, không có nhóm nào | $2{,}1\times 10^{10}$ | 2,1 | 98 % |

Dòng cuối là lời cảnh báo. Cation có ở đó, và nó tự do, mà muối chỉ làm phản ứng chậm đi 2 %. Bạn sẽ không bao giờ thấy điều ấy. Vì sao? Cation này háo hức đến mức nó lấy luôn phân tử dung môi đầu tiên ở bên cạnh. Còn một chloride thì trước hết phải đi qua chất lỏng, và không cặp chất nào gặp nhau nhanh hơn khoảng $10^{10}$ L/(mol s). Vậy dung môi thắng, vì nó đã ở sẵn đó. (Với dòng này, chúng tôi đã đặt giới hạn ấy vào chỗ của hằng số tính ra, vốn sẽ lớn hơn.)

Quy luật này đáng nhớ: *cation càng điềm tĩnh, cái phanh càng mạnh.* Một cation điềm tĩnh có thời gian nhìn quanh. Vậy một cái phanh là bằng chứng tốt cho một cation tự do. Không có phanh là bằng chứng cho một trong hai điều, và thí nghiệm không nói là điều nào.

Còn một cách đọc thứ ba, và nó cần một chương riêng. Chloride vừa rời đi có thể vẫn ngồi cạnh cation. Nó có thể quay về trước khi hai bên chia tay, và chloride từ bên ngoài chẳng can dự gì vào chuyện ấy. Đó là một cặp ion, và Chương 11 nói về nó.

Thế còn *tert*-butyl chloride, ví dụ của biết bao cuốn sách? Đó là một chất lỏng dễ bắt cháy và gây kích ứng [@pubchemtertbutylchloride2026]. Cation của nó chỉ có ba nhóm methyl giúp nó chứ không có vòng nào. Không cần tính gì, giờ bạn đã nói được mình nghĩ sẽ thấy gì khi thêm chloride: hầu như không có phanh.

::: check chk:the-common-ion
1. Với một cation, $k_{-1}/k_2$ bằng 25 L/mol. Nồng độ chloride nào làm tốc độ còn một nửa? Nồng độ nào làm nó còn một phần mười?
2. Trong @fig:hid-check-brake, ba hợp chất nhận thêm chloride, mỗi lúc một nhiều. Hợp chất nào chắc chắn tạo ra một cation tự do? Bạn nói gì về hai hợp chất kia?
3. Có người thêm sodium *bromide* vào phản ứng của một chloride. Ở đây bromide có phải là ion chung không? Tốc độ mất đi của chloride ấy có thể thay đổi không?
4. Ở cuối một lần chạy, một chloride vơi đi chậm hơn mức mà bậc một cho phép. Hãy nêu một thí nghiệm nữa, và nói nó sẽ cho thấy gì nếu có một cái phanh.
:::

::: figure fig:hid-check-brake {fig=o3-05-check-brake-or-not width=1}
Dành cho câu tự kiểm tra 2. Độ dốc đầu của ba hợp chất theo lượng chloride thêm vào, với tổng lượng muối được giữ bằng nhau. Mô hình.
:::
