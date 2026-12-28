---
title: "title: Ngọn đèn làm bằng chính nguyên tố ấy"
source: content/A3-instrumental-analysis/06-atoms-in-flames-and-plasmas/03-a-lamp-made-of-the-same-element.md
source_hash: 22cab0eb
translator: agent:vi-2026-12
reviewed_by: ""
---

Gần như mọi nguyên tử trong ngọn lửa đều có thể hấp thụ. Vậy hãy lấy một ngọn đèn trắng, một ngọn lửa có kẽm hoặc natri (sodium) và một máy đo phổ tốt, rồi tìm phần ánh sáng bị thiếu. Người ta đã làm thế ở thế kỉ 19 và thấy những vạch tối (@sec:lin-the-same-line-dark). Nhưng để đo lượng thì cách này hỏng. Vì sao?

## Một vạch hẹp đến đâu? {#sec:flm-narrow}

Một nguyên tử tự do chỉ nhận ánh sáng của một màu. "Một" ở đây sắc nét đến đâu? Các nguyên tử trong ngọn lửa bay tứ tung. Ở 2500 K, một nguyên tử natri đi được 1500 mét trong một giây. Nếu nó bay về phía ngọn đèn thì với nó ánh sáng hơi xanh hơn một chút, còn nếu nó bay ra xa thì hơi đỏ hơn một chút. Bạn đã gặp chuyện này ở tiếng còi của chiếc ô tô chạy ngang qua.

Độ dịch lớn bằng tỉ số của hai tốc độ. Ánh sáng đi được 300 triệu mét trong một giây. Vậy

$$ \frac{\Delta\lambda}{\lambda} \approx \frac{\qty{1.5}{} \times 10^{3}}{\qty{3.0}{} \times 10^{8}} = 5 \times 10^{-6}, \qquad \Delta\lambda \approx 5 \times 10^{-6} \times \qty{589}{nm} \approx \qty{3}{pm}. $$

Phép tính đầy đủ xét nguyên tử với mọi tốc độ và mọi hướng, rồi đo bề rộng ở nửa chiều cao. Với natri ở 2500 K, kết quả là 4,4 pm. Va chạm trong ngọn lửa còn làm vạch rộng thêm. Ta bỏ qua điều này, vì nó không làm thay đổi lập luận.

::: figure fig:flm-in-slit {fig=a3-06-line-inside-a-slit width=1}
Một vạch rộng 4,4 pm trong một dải 1 nm, đúng như một cái khe cho đi qua. Ở hình trên, vạch còn mảnh hơn cả nét mực. Hình dưới vẽ một đoạn hẹp hơn một trăm lần.
:::

Một cái khe thông thường cho qua một dải chừng 1 nm. Hãy so sánh: 1 nm là 1000 pm. Vạch hẹp hơn dải 227 lần.

## Ngọn đèn trắng sẽ thấy gì {#sec:flm-white-lamp}

::: example ex:flm-wide-lamp (Ánh sáng chưa từng gặp nguyên tử nào)
Hãy gửi ánh sáng đều qua một dải 1 nm. Giả sử có nhiều natri đến mức các nguyên tử lấy đi *tất cả* ánh sáng trong 4,4 pm của chúng. Máy đọc được độ hấp thụ bao nhiêu?

*Phần nào bị mất?* $4{,}4/1000 = 0{,}0044$. Đầu dò vẫn nhận được 0,9956 ánh sáng.

*Độ hấp thụ:* $A = -\log_{10} 0{,}9956 = 0{,}0019$.

*Đọc kết quả.* Ta đã coi vạch như một cái hộp có thành thẳng đứng. Với cái hộp như thế, đây là giá trị lớn nhất có thể có, vì ánh sáng ở bên cạnh không gặp nguyên tử nào có thể nhận nó. Vạch thật có rìa thoai thoải. Khi thêm natri, phần rìa cũng bắt đầu lấy ánh sáng, và số đọc nhích lên trên 0,0019 một chút. Nó không bao giờ thành con số dùng được, vì 0,0019 chìm mất trong độ run của phần lớn các máy.
:::

Bạn đã gặp lỗi này rồi. Trong A1, đó là ánh sáng không hề đi qua chất màu (@def:bee-stray-light). Ở đây lỗi không do cái hộp. Nó nằm trong bản chất của sự việc: dải thì rộng, mà vạch thì hẹp.

::: law law:flm-line-in-a-band (Một vạch trong một dải) {lean="none: một phần ánh sáng bị trừ đi, như trong ví dụ ngay phía trước"}
Ánh sáng đều trong một dải rộng $\Delta\lambda$ đi qua những nguyên tử chỉ hấp thụ trong một đoạn rộng $w$ nằm bên trong dải. Dù có bao nhiêu nguyên tử, độ hấp thụ cũng không vượt quá

$$ A_\mathrm{max} = -\log_{10}\left(1 - \frac{w}{\Delta\lambda}\right). $$ {#eq:flm-line-in-a-band}
:::

Bạn có thể dùng một cái khe hẹp hơn. Muốn có $A_\mathrm{max} = 1$ thì dải không được rộng hơn $w/0{,}9$, tức chừng 5 pm. Có những máy đo phổ làm được việc này, nhưng chúng chỉ cho rất ít ánh sáng của một ngọn đèn thường đi qua.

## Đảo ngược câu hỏi {#sec:flm-same-element}

Nếu không làm được dải hẹp như vạch, thì hãy làm cho *ngọn đèn* hẹp. Ngọn đèn nào phát ra đúng thứ ánh sáng mà nguyên tử kẽm hấp thụ? Chính các nguyên tử kẽm.

::: definition def:flm-hollow-cathode-lamp (Đèn cathode rỗng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Đèn cathode rỗng** là một ngọn đèn kín chứa một chút khí hiếm. Một trong hai điện cực của nó là một cái cốc nhỏ làm bằng nguyên tố cần đo, hoặc được lót bằng nguyên tố ấy. Đèn phát ra các vạch sắc nét của nguyên tố này.
:::

::: figure fig:flm-lamp {fig=a3-06-lamp-with-a-hollow-cup width=1}
Một ngọn đèn cathode rỗng và chuyện xảy ra trong cái cốc của nó. Ion của khí hiếm đập vào kim loại và đánh bật các nguyên tử ra. Va chạm nâng những nguyên tử này lên, và chúng phát sáng.
:::

Một điện áp xé vài nguyên tử của chất khí thành ion và electron. Các ion bay về phía cái cốc, đập vào nó và đánh bật nguyên tử kim loại ra khỏi thành cốc. Bây giờ những nguyên tử ấy được tự do. Ở trong cốc, chúng bị va, được nâng lên và phát ra các vạch của mình [@wikipediahollowcathode2026]. Ngọn đèn là một ống thuỷ tinh kín có điện áp cao. Không ai mở nó, và một ngọn đèn dùng cho đồng hay cho nickel (niken) sẽ đóng kín đến ngày cuối cùng của nó.

*Vạch của ngọn đèn có đủ hẹp không?* Nó phải hẹp hơn vạch của các nguyên tử trong ngọn lửa, nếu không thì một phần ánh sáng của nó lại đi qua bên cạnh chúng. Các nguyên tử kim loại trong đèn nguội hơn và bay chậm hơn, mà khí trong đèn loãng, nên chúng ít va chạm hơn. Hãy ước chừng trong đèn là 600 K. Khi ấy vạch của natri rộng 2,2 pm, bằng một nửa so với trong ngọn lửa.

::: figure fig:flm-lamp-line {fig=a3-06-lamp-line-narrower-than-atom-line width=1}
Ba bề rộng trên cùng một trục: dải của cái khe, phần mà các nguyên tử có thể hấp thụ, và ánh sáng của ngọn đèn. Toàn bộ ánh sáng của đèn rơi vào nơi các nguyên tử hấp thụ. Bề rộng tính từ tốc độ của nguyên tử, cho 2500 K và cho nhiệt độ ước chừng 600 K.
:::

Bây giờ cái khe có một việc dễ. Nó không phải cắt riêng vạch ấy ra. Nó chỉ cần ngăn những vạch *khác* của ngọn đèn, mà các vạch này thường cách nhau vài phần mười nanômét. Phần việc tinh tế thì ngọn đèn đã làm xong.

Năm 1955, Alan Walsh công bố một bài báo về việc dùng phổ hấp thụ nguyên tử trong phân tích hoá học [@walsh1955]. Ý tưởng ấy sống tiếp trong những máy có đèn và ngọn lửa mà các phòng thí nghiệm dùng ngày nay.

## Năm cái hộp theo thứ tự khác {#sec:flm-five-boxes}

::: figure fig:flm-instrument {fig=a3-06-absorption-instrument width=1}
Máy đo hấp thụ, với năm cái hộp của tập này. Bộ chọn đứng *phía sau* mẫu.
:::

Trong máy đo phổ dùng cho chất màu, bộ chọn có thể đứng trước cuvette. Ở đây nó đứng phía sau ngọn lửa. Lí do nằm ở ngọn lửa. Ngọn lửa cũng là một cái đèn. Nó phát ra nhiều màu, và bộ chọn ngăn phần lớn các màu ấy không cho tới đầu dò.

Nhưng có một ánh sáng qua được bộ chọn: ánh sáng của chính ngọn lửa nằm trong dải của vạch, cùng với ánh sáng do các nguyên tử bị kích thích phát ra. Đầu dò sẽ đếm nó như ánh sáng của đèn.

::: figure fig:flm-flicker {fig=a3-06-flicker-the-lamp width=1}
Đèn bật rồi tắt, còn ánh sáng của ngọn lửa thì ở lại. Hiệu giữa lúc "bật" và lúc "tắt" là ánh sáng của riêng ngọn đèn. Một mô hình với những con số do chúng tôi đặt ra.
:::

::: example ex:flm-flicker (Một ngọn đèn nhấp nháy)
Một mô hình với những con số do chúng tôi đặt ra. Khi mẫu ở trong ngọn lửa, đầu dò chỉ 62 lúc đèn bật và 12 lúc đèn tắt. Với mẫu trắng, nó chỉ 112 và 12.

*Không dùng mẹo:* $A = \log_{10}(112/62) = 0{,}257$.

*Có dùng mẹo:* ánh sáng của đèn là $112 - 12 = 100$ với mẫu trắng và $62 - 12 = 50$ với mẫu. Vậy $A = \log_{10}(100/50) = 0{,}301$.

*Đọc kết quả.* Ánh sáng của ngọn lửa đã làm độ hấp thụ nhỏ đi 15 phần trăm. Đó là ánh sáng lạc, và ở đây ta đo được nó rồi trừ đi, vì nó không nhấp nháy.
:::

## Còn gì khác lấy mất ánh sáng {#sec:flm-background}

Những hạt chưa thành khí làm tán xạ ánh sáng, chủ yếu ở dưới 300 nm [@harveyac21atoms]. Các phân tử trong ngọn lửa thì hấp thụ. Cả hai đều lấy bớt ánh sáng của ngọn đèn, và đầu dò gọi phần ấy là kẽm.

Lối ra là dùng @law:flm-line-in-a-band làm công cụ. Hãy gửi qua ngọn lửa một ánh sáng thứ hai, từ một ngọn đèn có phổ rộng và đều. Trong một dải 1 nm, các nguyên tử kẽm gần như không lấy gì của ánh sáng này: ít hơn 0,001. Còn các hạt và các phân tử lấy ánh sáng của cả dải. Vậy

- ánh sáng của đèn kẽm yếu đi vì kẽm *và* vì mọi thứ khác;
- ánh sáng rộng chỉ yếu đi vì mọi thứ khác.

Hiệu của hai phần này là kẽm. Điều từng là lỗi trong @ex:flm-wide-lamp giờ thành một cách để thấy mọi thứ *trừ* các nguyên tử.

::: pitfall
Phép hiệu chỉnh này đúng nếu nền trải đều trên cả dải. Nếu một phân tử có những vạch sắc nét riêng thì ánh sáng rộng và vạch của đèn thấy những thứ khác nhau. Khi ấy hiệu số sai, và không có gì trên màn hình báo cho bạn biết.
:::

::: figure fig:flm-check-lamp {fig=a3-06-check-why-this-lamp width=0.95}
Dùng cho phần tự kiểm tra: một ngọn lửa có đồng và kẽm, và ba ngọn đèn để chọn.
:::

::: check chk:flm-lamp
1. Trong @fig:flm-check-lamp, có người muốn biết lượng đồng. Người ấy lấy ngọn đèn nào, và kẽm trong ngọn lửa làm gì với số đọc?
2. Một cái khe cho qua 0,2 nm thay vì 1 nm. Khi ấy độ hấp thụ của @ex:flm-wide-lamp có thể lớn đến bao nhiêu?
3. Vì sao máy này cần một ngọn đèn mới cho nguyên tố tiếp theo, còn máy đo phổ dùng cho chất màu thì giữ nguyên ngọn đèn của nó?
4. Ánh sáng của ngọn lửa không nhấp nháy. Điều gì sẽ xảy ra nếu ánh sáng của đèn và ánh sáng của ngọn lửa cùng nhấp nháy với nhau?
:::
