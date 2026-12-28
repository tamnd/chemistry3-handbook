---
title: Một tia làm gì với một nguyên tử
source: content/P10-nuclear-and-radiochemistry/05-rays-meet-matter/01-what-a-ray-does-to-an-atom.md
source_hash: ae206b81
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phân tử nitrogen (nitơ) lơ lửng trong không khí, và một hạt alpha bay ngang qua. Cuộc ghé thăm kết thúc trong khoảng $2\times10^{-17}$ giây. Trong thời gian ấy, chính ánh sáng cũng chỉ đi được một quãng bằng hai mươi nguyên tử xếp hàng. Vậy mà đã có gì đó thay đổi. *Phân tử mất một electron.*

## Một cái kéo lúc đi ngang {#sec:rys-pull-in-passing}

Hai bên không chạm vào nhau. Hạt alpha có điện tích +2, mỗi electron của phân tử có điện tích −1, và lực hút giữa chúng vươn qua khoảng không (@law:bon-coulomb). Trong khoảnh khắc có một cái giật mạnh về một phía. Nếu nó đủ mạnh, một electron bật ra (@fig:rys-tearing).

::: figure fig:rys-tearing {fig=p10-05-tearing-off-electrons width=1}
Một hạt alpha đi qua một chất khí. Sau lưng nó là những cặp: một phân tử thiếu một electron, và electron mà phân tử ấy đã mất. Có những phân tử chỉ bị lay một cái. Hình vẽ của chúng tôi, không theo tỉ lệ.
:::

Cái còn lại gọi là một *[cặp ion]{.idx}*: một phân tử dương, và một electron sớm muộn cũng đậu lại trên một phân tử khác. *Bức xạ ion hoá* có tên từ đây. Hoá học theo sau ngay lập tức, vì một ion của nitrogen hay của nước là một thứ dễ phản ứng, và nó chẳng bận tâm electron của mình đã đi đâu.

Không phải lần ghé nào cũng kết thúc như thế. Nhiều electron chỉ được nâng lên một mức cao hơn rồi rơi trở lại, và năng lượng ra đi dưới dạng ánh sáng hoặc hơi ấm. Một số liên kết đứt. Và thỉnh thoảng một electron bị va trúng đến mức văng đi đủ nhanh để tự nó giật ra những electron khác.

## Ba mươi tư electronvôn {#sec:rys-thirty-four}

Một cặp tốn bao nhiêu? Với nitrogen, electron rẻ nhất giá 15,6 eV, và với oxygen (oxi) là 12,1 eV (@sec:pes-three-bands). Bạn có thể chờ đợi khoảng 15 eV cho mỗi cặp trong không khí. Người ta đã đo bằng cách chặn electron trong không khí rồi đếm điện tích, và được con số hơn gấp đôi. Các electron trên 10 keV cần 33,97 eV trong không khí khô, và với các ion nặng thì con số khuyến nghị là 34,5 ± 0,5 eV [@krajcarbronic2008]. *Chúng tôi lấy 34 eV cho tất cả.* Phần dôi ra không phải là lỗi. Đó là giá của mọi lần ghé mà không electron nào bật ra.

::: figure fig:rys-ladder {fig=p10-05-ladder-of-electronvolts width=1}
Năng lượng của một gói, mỗi bậc gấp mười lần bậc trước. Một cặp ion đắt gấp mười lần một liên kết. Một phân rã hạt nhân có thể trả cho hàng trăm hay hàng trăm nghìn cặp.
:::

::: example ex:rys-ion-pairs (Một hạt alpha tạo ra bao nhiêu cặp?)
*Câu hỏi.* Hạt alpha của radon-222 (rađon) có 5,49 MeV. Nó để lại bao nhiêu cặp ion trong không khí?

*Kế hoạch.* Nó dừng lại trong không khí, vậy nó tiêu hết. Hãy chia số nó có cho giá của một cặp.

*Cách làm.*
$$ \frac{\qty{5.49e6}{}\ \mathrm{eV}}{34\ \mathrm{eV}} = \qty{161000}{} . $$

*Kiểm tra.* Hãy tính điện tích. Trong 161 000 electron có $161\,000\times1{,}602\times10^{-19}\ \mathrm{C} = 2{,}6\times10^{-14}$ C. Nếu mỗi giây có một hạt alpha đến thì đó là một dòng điện 26 femtôampe. Nó nhỏ xíu. Với nhiều phân rã cùng lúc thì đo được, và chính từ một dòng điện như thế, Ernest Rutherford đã đọc ra chu kì bán rã đầu tiên vào năm 1900 (@sec:the-curve-of-1900).

*Điều đó nghĩa là gì.* Một hạt nhân phân rã, và hơn một trăm nghìn phân tử mất một electron. *Đó là lí do vì sao đếm được từng phân rã đơn lẻ.* Không biến cố nào khác trong hoá học kêu to đến thế.
:::

@fig:rys-how-many-pairs đặt ba hạt cạnh nhau. Electron của tritium (triti) là yếu đối với một tia hạt nhân, vậy mà nó vẫn tạo ra hơn năm trăm cặp.

::: figure fig:rys-how-many-pairs {fig=p10-05-how-many-pairs width=1}
Số cặp ion trong không khí do ba hạt dừng lại ở đó, tính với 34 eV cho mỗi cặp. Với tritium và carbon-14, chúng tôi lấy năng lượng lớn nhất mà electron của chúng có thể có. Phần lớn có ít hơn.
:::

## Nhanh, và nhanh đến đâu {#sec:rys-how-fast}

::: example ex:rys-how-fast (Hai hạt chạy đua)
*Câu hỏi.* Hãy so tốc độ của hạt alpha 5,49 MeV với tốc độ của một electron 156 keV, electron nhanh nhất từ carbon-14.

*Kế hoạch.* Với hạt alpha, công thức ở trường $E = \tfrac12 mv^2$ là đủ. Năng lượng nghỉ $mc^2$ của một hạt alpha là 3727 MeV, lớn hơn rất nhiều so với 5,49 MeV của nó. Với electron thì năng lượng nghỉ chỉ có 511 keV, nên ta cần công thức của thuyết tương đối,
$$ \frac{v}{c} = \sqrt{1-\frac{1}{\left(1+E/mc^2\right)^2}} . $$ {#eq:rys-speed}

*Cách làm.* Alpha: $v/c = \sqrt{2\times5{,}49/3727} = 0{,}0543$, vậy $v = 16\,300$ km/s. Electron: $1 + 156/511 = 1{,}305$, và $v/c = \sqrt{1-1/1{,}305^2} = 0{,}643$.

*Kiểm tra.* Hãy đưa cả hạt alpha vào @eq:rys-speed. Ta được 0,0542, vậy công thức ở trường là đủ tốt. Với electron thì công thức ấy cho 0,78, nhiều hơn một phần năm.

*Điều đó nghĩa là gì.* Hạt alpha có năng lượng gấp 35 lần electron và tốc độ bằng một phần mười hai. Nó chậm và có điện tích gấp đôi, nên nó giật mỗi electron lâu hơn và mạnh gấp đôi. *Đó là nửa đầu của câu trả lời cho câu hỏi mở chương.*
:::

## Rốt cuộc năng lượng đi đâu {#sec:rys-heat}

Cuối cùng mọi thứ đều thành hơi ấm. Các ion tìm lại được electron, các phân tử bị lay trở lại yên, và không khí ấm hơn trước một chút. Ấm hơn bao nhiêu? Một gam nước cần 4,2 J để nóng lên một độ. Một hạt alpha mang đến $8{,}8\times10^{-13}$ J. Phải có năm triệu triệu hạt như thế.

Một ngụm trà ấm đưa vào người bạn khoảng một nghìn jun. Các liều trong Chương 6 phần lớn là vài phần nghìn jun cho mỗi kilôgam, vậy mà chúng vẫn đáng kể. Trà rải năng lượng của nó ra, chưa đến một phần mười electronvôn cho mỗi phân tử, và không liên kết nào nhận thấy. Một tia thì phát ra những gói làm vỡ đồ. *Cái làm cho một tia khác đi không phải là tổng lượng, mà là cỡ của từng gói.* Bạn đã biết ý này từ ánh sáng, khi một ngọn đèn tím yếu làm được điều mà một ngọn đèn đỏ mạnh không làm được (@sec:lin-weak-lamp-wins). Chương 6 biến ý ấy thành một liều (@ex:dse-warming).

## Còn photon thì sao? {#sec:rys-and-the-photon}

Photon không có điện tích. Nó không thể giật thứ gì lúc đi ngang, nên không để lại vệt nào. Với phần lớn các nguyên tử trên đường đi, dường như nó chưa hề có mặt. Chỉ khi nó kết thúc, hoặc mất một phần của mình, nó mới làm bật ra một electron, và electron này thì nhanh (@sec:rys-one-takes-all). Từ lúc ấy, chính *electron* tạo ra các cặp, hàng nghìn cặp, y như một tia beta.

Vậy hãy giữ điều này suốt cả chương: *mọi tia đều làm việc của mình qua những hạt mang điện đang chậm lại.* Alpha và beta chính là những hạt như thế. Gamma thì trước hết phải tạo ra một hạt.

:::: check chk:rys-pairs-or-energy
::: figure fig:rys-check-pairs {fig=p10-05-check-pairs-or-energy width=1}
Hai hạt, mỗi hạt 1 MeV, dừng lại trong không khí. Hai ô còn trống.
:::

1. Hãy điền vào hai ô trống của @fig:rys-check-pairs.
2. Một electron và một hạt alpha đều có 1 MeV. Hạt nào để lại nhiều cặp hơn trên *milimét đầu tiên*, và vì sao?
3. Vì sao giá của một cặp cao hơn năng lượng ion hoá?
4. Một photon 662 keV đã đi qua mười xentimét không khí mà chưa kết thúc. Nó đã tạo ra bao nhiêu cặp ở đó?
::::
