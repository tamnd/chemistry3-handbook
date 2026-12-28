---
title: "title: Từ một tổng đến một phổ"
source: content/A3-instrumental-analysis/07-infrared-and-raman-instruments/02-from-a-sum-to-a-spectrum.md
source_hash: 471ce0af
translator: agent:vi-2026-12
reviewed_by: ""
---

Một màu viết một sóng. Một ngọn đèn có nhiều màu, và đầu dò nhận tất cả cùng một lúc. Nó không nói được "phần này của tôi là do màu đỏ". Ở mỗi lúc nó chỉ có một con số, là tổng. Làm sao từ tổng mà về lại các phần?

## Hai màu dâng lên rồi lịm đi {#sec:ift-swell}

Hãy bắt đầu với hai màu. Một màu có $\qty{1000}{cm^-1}$, màu kia có $\qty{1125}{cm^-1}$. Trên một quãng 80 µm, màu thứ nhất có 8 sóng và màu thứ hai có 9 sóng.

::: figure fig:ift-two-colours {fig=a3-07-two-colours-beat width=1}
Hai sóng và tổng của chúng, trên 160 µm hiệu đường đi. Ở đây và trong mọi hình sau, nửa ánh sáng không đổi được bỏ đi.
:::

Ở vạch 0 cả hai đều ở đỉnh. Sau 40 µm, sóng thứ nhất đã đi 4 vòng và sóng thứ hai đi 4 vòng rưỡi. Một sóng ở trên trong khi sóng kia ở dưới, và tổng gần như phẳng. Sau 80 µm, sóng thứ hai vượt trước trọn một vòng, và cả hai lại ở đỉnh.

Đây chính là cây đàn ghi-ta. Tổng dâng lên mỗi khi một sóng đã hơn sóng kia trọn một vòng. Muốn thế phải đi quãng $1/(1125 - 1000) = \qty{0.008}{cm}$, tức 80 µm. Với hai vạch bất kì, nếu chúng cách nhau $\Delta\tilde\nu$ thì tổng dâng lên một lần trên quãng

$$\delta_\mathrm{swell} = \frac{1}{\Delta\tilde\nu}.$$ {#eq:ift-swell}

Hai vạch càng gần nhau thì đường từ lần dâng này đến lần dâng sau càng dài. Bạn đã thấy câu trả lời cho phần dự đoán sẽ đến từ đâu.

## Ngọn đèn tạo ra một cú vọt {#sec:ift-flash}

Bây giờ đến mọi màu của một ngọn đèn nóng cùng một lúc, hàng trăm màu, không có khoảng trống nào ở giữa.

::: figure fig:ift-flash {fig=a3-07-white-light-flash width=1}
Phía trên, mười ba trong số rất nhiều sóng. Phía dưới, tổng của tất cả, với một mô hình của ngọn đèn. Chúng chỉ đồng ý với nhau ở một chỗ.
:::

Ở vạch 0, sóng nào cũng ở đỉnh, dù dài hay ngắn, vì không có chùm nào bị chậm. Vậy tất cả cộng lại, và đầu dò nhận một cú vọt. Đi thêm vài micrômét, có sóng ở trên, có sóng ở dưới, và tổng gần như chẳng còn gì. Các sóng không bao giờ đồng ý với nhau lần nữa. Một đám đông cùng bắt đầu vỗ tay sẽ lệch nhịp sau vài cái, nếu mỗi người có một tốc độ riêng.

Nhân tiện, điều này giúp cho máy. Một màu thì không nói được vạch 0 ở đâu (@pit:ift-bright-again). Cú vọt thì nói được. Nó đứng trong bản ghi như một lá cờ: ở đây hai đường dài bằng nhau.

Cả bản ghi gọi là *giao thoa đồ* (@def:fou-interferogram). Trông nó nghèo nàn. Một cú vọt, và hai bên là một cái đuôi dài run nhè nhẹ. Ai thấy nó lần đầu cũng tưởng cú vọt là tín hiệu và cái đuôi là nhiễu. Thật ra gần như ngược lại: cú vọt cho biết là có một ngọn đèn, còn cái đuôi giữ các vạch. Nếu một chất khí lấy đi ánh sáng ở một chỗ hẹp thì trong đám đông thiếu mất một sóng. Ở cú vọt chẳng ai thấy thiếu nó, vì nó là một trong hàng trăm sóng. Nhưng ở tít ngoài xa, nơi các sóng khác đã triệt tiêu nhau, bạn thấy cái lỗ mà nó để lại.

## Có bao nhiêu phần của bạn ở trong này? {#sec:ift-ask}

Bây giờ ta đi ngược lại. Ta có tổng, và muốn biết trong đó có bao nhiêu phần của một sóng nào đó. Ta hỏi cái tổng, hết sóng này đến sóng khác: *có bao nhiêu phần của bạn ở trong này?*

Câu hỏi ấy là một phép tính nhỏ. Viết sóng bên dưới tổng, chỗ nào ứng với chỗ nấy. Nhân từng cặp, rồi cộng mọi tích lại.

::: figure fig:ift-ask {fig=a3-07-ask-for-one-colour width=1}
Tám số đọc của một tổng, nhân với ba sóng. Các tích là các thanh, và bên phải là kết quả khi cộng chúng lại.
:::

::: example ex:ift-eight-readings (Tìm hai sóng bằng một cây bút chì)
*Câu hỏi.* Một đầu dò cho tám số đọc: 3; 0,71; 0; −0,71; −3; −0,71; 0; 0,71. Trong các sóng có 1, 2 và 3 vòng, sóng nào ở trong đó, và mỗi sóng có bao nhiêu?

*Nhân rồi cộng.*

| Vị trí | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Tổng |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| số đọc | 3 | 0,71 | 0 | −0,71 | −3 | −0,71 | 0 | 0,71 | |
| sóng 1 | 1 | 0,71 | 0 | −0,71 | −1 | −0,71 | 0 | 0,71 | |
| tích | 3 | 0,5 | 0 | 0,5 | 3 | 0,5 | 0 | 0,5 | 8 |
| sóng 2 | 1 | 0 | −1 | 0 | 1 | 0 | −1 | 0 | |
| tích | 3 | 0 | 0 | 0 | −3 | 0 | 0 | 0 | 0 |
| sóng 3 | 1 | −0,71 | 0 | 0,71 | −1 | 0,71 | 0 | −0,71 | |
| tích | 3 | −0,5 | 0 | −0,5 | 3 | −0,5 | 0 | −0,5 | 4 |

*Chia cho một nửa số vị trí,* ở đây là chia cho 4. Ta được 2, 0 và 1.

*Câu trả lời.* Hai lần sóng thứ nhất, không có chút nào của sóng thứ hai, một lần sóng thứ ba. Và đúng là đã làm như thế: chúng tôi cộng $2 \times$ sóng 1 với $1 \times$ sóng 3 trước khi đưa các con số cho bạn xem.
:::

Vì sao cách này dùng được? Hãy nhìn các tích của sóng thứ nhất. Chúng không bao giờ âm. Chỗ nào sóng ở trên thì số đọc cũng ở trên, chỗ nào sóng ở dưới thì số đọc cũng ở dưới, và âm nhân với âm thành dương. Sóng tìm thấy chính mình, ở mọi vị trí. Với sóng thứ hai thì khác. Có chỗ hai bên đồng ý, có chỗ không, và cuối cùng chúng triệt tiêu nhau. Sóng nào không có trong tổng thì chẳng được gì.

Còn một câu hỏi về sóng thứ ba. Nó có vài tích âm, dù nó có ở trong tổng. Các tích âm ấy là do sóng thứ nhất gây rối. Nhưng cộng trên trọn chiều dài thì phần gây rối bằng 0, và cái còn lại là phần của chính sóng thứ ba. Trong @exr:ift-why-it-works bạn sẽ chứng tỏ rằng đây không phải là may mắn.

Toàn bộ bí mật của cái hộp trong phòng thí nghiệm là thế. Máy tính đặt câu hỏi ấy cho từng số sóng, vài nghìn lần, rồi vẽ các câu trả lời cạnh nhau. Hình vẽ đó là phổ. Phép tính này gọi là *biến đổi Fourier*, và có một cách làm nhanh (@sec:fou-fast-way). Hai chữ FT trong FTIR là từ đó mà ra.

::: figure fig:ift-sum-and-spectrum {fig=a3-07-sum-and-spectrum width=1}
Phía trên, tổng của ba vạch, tính cho một quãng 500 µm. Phía dưới, các câu trả lời khi hỏi 700 sóng khác nhau.
:::

Vậy đâu là phép đo, hình trên hay hình dưới? Đầu dò đã viết hình trên. Hình dưới được tính ra từ nó. Nhưng không có gì thêm vào và không có gì mất đi. Hai hình nói cùng một điều bằng hai thứ tiếng. (Và vì có một máy tính đứng ở giữa, bạn có thể bảo nó cho xem cái tổng. Phần lớn các chương trình có một nút cho việc đó. Khi một phổ trông kì lạ, đó là chỗ nên xem trước tiên.)

::: figure fig:ift-both-at-once {fig=a3-07-both-at-once width=1 interactive=both-at-once}
Hai vạch và tổng của chúng. Trong hình động, bạn đẩy vạch thứ hai và đổi độ cao của nó, và cả hai hình đều trả lời.
:::

Có một điều cần thấy trong @fig:ift-both-at-once trước khi bạn đi tiếp. Kéo một vạch xuống đến khi nó mất hẳn, và tổng thay đổi *ở khắp nơi*, từ vị trí đầu đến vị trí cuối. Mỗi vạch của phổ sống trong mọi vị trí của tổng. Và mỗi vị trí của tổng có một chút của mọi vạch. Vì thế hỏi phần nào của tổng là "nhóm C=O" thì chẳng ích gì.

::: figure fig:ift-check-which {fig=a3-07-check-which-spectrum width=1}
Phía trên, ba tổng. Phía dưới, ba phổ, xếp theo thứ tự khác.
:::

::: check chk:ift-which
Hãy nhìn @fig:ift-check-which.

1. Phổ nào của A, phổ nào của B và phổ nào của C?
2. Trong các tổng, bạn nhìn ra khoảng cách giữa hai vạch bằng cách nào?
3. Ở C, tổng chỉ dâng trở lại khi gần đến cuối. Nếu hai vạch ở 1000 và $\qty{1040}{cm^-1}$ thì tổng sẽ lại cao như lúc đầu ở hiệu đường đi nào?
4. B sẽ trông ra sao nếu vạch của nó đứng ở 2200 thay cho 1100?
:::
