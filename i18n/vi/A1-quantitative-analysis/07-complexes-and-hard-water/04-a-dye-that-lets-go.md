---
title: Một chất màu biết buông ra
source: content/A1-quantitative-analysis/07-complexes-and-hard-water/04-a-dye-that-lets-go.md
source_hash: 3b98f8f9
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Chương 5, một chất màu canh chừng các proton và đổi màu khi chúng trở nên hiếm. Ở đây chất màu phải canh chừng một kim loại. Vậy nó cần có một bàn tay của riêng mình.

## Một bàn tay yếu hơn, và có màu {#sec:edt-weaker-hand}

::: definition def:edt-metal-indicator (Chất chỉ thị kim loại) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Chất chỉ thị kim loại** là một chất màu liên kết với ion kim loại, có một màu khi mang kim loại và một màu khác khi không mang.
:::

Calmagite là một chất màu như vậy. Ở pH 10, nó màu xanh lam. Khi một ion magnesium ngồi trên nó, nó có màu đỏ rượu vang [@harveyedta2026]. Trong bình có một chút calmagite trước khi phép chuẩn độ bắt đầu, và bình có màu đỏ, vì kim loại có thừa. Bây giờ EDTA đến. Trước hết nó lấy các ion tự do, từng ion một, và trong một thời gian dài không có gì thay đổi. Khi các ion tự do đã hết, nó lấy những ion cuối cùng ra khỏi tay chất màu (@fig:edt-dye-lets-go):

$$ \ce{MgIn- + HY^3- -> MgY^2- + HIn^2-} . $$ {#eq:edt-dye}

Ở đây In là chất màu. Bên trái nó đỏ, và bên phải nó xanh.

::: figure fig:edt-dye-lets-go {fig=a1-07-dye-holds-then-lets-go width=1}
Chất màu ở trước, gần và tại điểm cuối. Màu đỏ thuộc về cặp chất màu và magnesium. Màu xanh thuộc về chất màu không có kim loại. Ở giữa, cả hai đều có mặt, và bình có màu tím.
:::

Chất màu phải làm hai việc không dễ đi đôi với nhau. Nó phải giữ kim loại đủ chặt để còn đỏ khi vẫn có kim loại. Và nó phải buông ra ngay lúc EDTA đòi. Vậy bàn tay của nó phải yếu hơn bàn tay của EDTA, nhưng không được yếu hơn quá nhiều. @fig:edt-grips so sánh chúng. Các hằng số của chất màu, ở pH 10, lấy từ một bài báo của hai nhà giáo, còn hai người ấy lấy chúng từ một phép đo cũ hơn [@yappert1997].

::: figure fig:edt-grips {fig=a1-07-ladder-of-grips width=1}
Ai giữ chặt đến đâu, ở pH 10. Mỗi bậc là một luỹ thừa của mười trong hằng số. EDTA đứng trên chất màu với cả hai kim loại. Nhưng chất màu giữ calcium yếu hơn magnesium nhiều.
:::

| Ở pH 10 | $\log_{10} K'$ với EDTA | $\log_{10} K'$ với calmagite |
| --- | --: | --: |
| Mg | 8,35 | 5,69 |
| Ca | 10,25 | 3,64 |

Khi một nửa chất màu đang giữ kim loại, pM bằng logarit của hằng số của nó. Đó chính là quy tắc của các chất màu ở Chương 5, nơi màu đổi ở p$K_\mathrm{a}$ (@sec:abt-dye). Vậy với magnesium, màu đi được nửa đường ở pMg = 5,69. Điểm cuối của một phép chuẩn độ magnesium nằm ở 5,53. Như thế là khớp.

## Một chút magnesium {#sec:edt-trace}

Với calcium thì không khớp. Chất màu đổi ở pCa = 3,64, mà vách đứng chạy từ 4,79 đến 8,16. Vách đứng còn chưa bắt đầu thì màu đã mất.

@fig:edt-trace cho thấy điều đó với cái bình 2,50 mmol/L. Khi chỉ có calcium, một phần mười chất màu đã xanh trước khi 2 mL chảy vào. Ở 11,1 mL nó xanh một nửa, và ở 12,3 mL thì gần như xanh hết. Bạn sẽ thấy một màu đỏ nhạt dần chậm chạp, ngay từ những mililít đầu tiên, và không bao giờ biết lúc nào phải dừng.

::: figure fig:edt-trace {fig=a1-07-trace-of-magnesium width=1}
Tỉ phần chất màu còn đỏ, cho ba thứ nước có cùng 2,50 mmol/L kim loại. Chỉ thứ nước đầu tiên không có magnesium. Điểm cuối của cả ba đều ở 12,50 mL.
:::

Bây giờ cứ một trăm ion, hãy để một ion là magnesium. Mãi đến 11,6 mL mới có một phần mười chất màu xanh, đến 12,47 mL nó xanh một nửa, và ở 12,50 mL nó đã xanh chín phần mười. Điểm cuối rõ hẳn. Magnesium đã làm gì?

Nó ngồi trên chất màu, vì chất màu lấy nó trước calcium. EDTA thì lấy calcium trước, vì ở đó bàn tay của EDTA khoẻ hơn. Vậy magnesium trên chất màu là kim loại cuối cùng được đón đi. Nó là người gác cửa, và nó rời đi khi mọi người khác đã về hết.

Nước của làng dưới tự mang magnesium đến, 0,90 mmol/L, và không cần ai giúp. Một loại nước khoáng gần như không có magnesium thì cần. Khi đó phòng thí nghiệm cho thêm vào dung dịch đệm một ít phức chất đã khép của magnesium và EDTA, $\ce{MgY^2-}$ [@harveyedta2026]. Đó là một ý hay. Calcium lấy cái càng và thả magnesium ra, một đổi một. Đến điểm cuối, magnesium lại nhận được một cái càng. Tổng không thay đổi, và không phải trừ đi gì cả.

## Khi chất màu không bao giờ buông {#sec:edt-blocked}

Nếu bàn tay của chất màu lại là bàn tay khoẻ hơn thì sao? Khi đó màu không bao giờ đổi. Bạn đi qua điểm cuối, bạn thêm tiếp 10 mL, và bình vẫn đỏ như trước. Người ta nói một chất màu như thế đã bị khoá (@fig:edt-blocked).

::: figure fig:edt-blocked {fig=a1-07-blocked-dye width=1}
Hai cái bình sau điểm cuối, cả hai đều có càng tự do. Bên trái, chất màu đã trao kim loại của nó đi. Bên phải, một kim loại khác ngồi trên chất màu, và không cái càng nào lấy được nó.
:::

Có hai đường dẫn vào cái bẫy này. Hằng số của chất màu với kim loại có thể lớn hơn hằng số của EDTA. Hoặc nó nhỏ hơn, nhưng kim loại rời chất màu chậm đến mức không ai đợi được. Nhôm là một trường hợp đã biết: nó khoá nhanh nhiều chất màu, còn với chính EDTA thì nó phản ứng chậm [@yang2006]. Và chỉ cần rất ít. Nếu trong nước của bạn có một chút kim loại như thế, nó tìm thấy chất màu, vì chất màu cũng ít. @sec:edt-hide-it và @sec:edt-way-back có hai lối ra.

Có một rắc rối thứ ba, đơn giản hơn hai cái kia. Chất màu vô dụng trong một cái bình tự nó đã có màu đậm. Đồng với ammonia có màu xanh lam đậm, và một sự đổi màu từ đỏ sang xanh trong đó thì khó mà thấy được. Khi ấy phải có một dụng cụ nhìn hộ bạn, một dụng cụ chỉ thấy một màu duy nhất, hoặc cảm nhận kim loại bằng một điện cực.

::: check chk:edt-which-colour
Một cái bình có 50,00 mL nước cứng 2,50 mmol/L, trong đó có khá nhiều magnesium, và một ít calmagite. EDTA có nồng độ 0,0100 mol/L. @fig:edt-check-colour cho thấy bốn cái cốc.

1. Bạn thấy cốc nào ở 6 mL, cốc nào ở 12,49 mL và cốc nào ở 13 mL?
2. Ở 25 mL là cốc nào?
3. Một cái bình thứ hai có màu đỏ rượu vang ở 13 mL, và cả ở 20 mL. Hãy nêu hai lí do có thể có.
4. Vì sao không ai dùng một chất màu giữ magnesium với $\log_{10} K' = 9$?
:::

::: figure fig:edt-check-colour {fig=a1-07-check-which-colour width=1}
Dùng cho phần kiểm tra. Bốn cái cốc có cùng một chất màu.
:::

Chất màu cho bạn biết khi nào tất cả kim loại đã hết. Nó không cho biết đó là kim loại *nào*. Trong cốc nước của làng dưới, calcium và magnesium trả lời bằng cùng một giọng, còn cái ấm thì để ý đến chỗ khác nhau.
