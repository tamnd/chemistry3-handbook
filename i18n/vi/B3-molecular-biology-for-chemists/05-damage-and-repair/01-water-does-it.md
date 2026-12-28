---
title: Nước làm việc đó
source: content/B3-molecular-biology-for-chemists/05-damage-and-repair/01-water-does-it.md
source_hash: d91d92a5
translator: agent:vi-2026-12
reviewed_by: ""
---

Nước là kẻ thù lâu đời nhất của một văn bản. Ta nghĩ đến những cuốn sách ướt, nhưng ở đây ta nói đến một thứ nhỏ hơn. Một phân tử nước có thể tách một chữ khỏi đường của nó, và có thể biến một chữ thành một chữ khác. Cả hai đều là thuỷ phân, như bạn đã biết ở một ester. Và cả hai đều chậm, nếu không thì trên đời đã chẳng có DNA.

## Một chữ rụng xuống {#sec:dmg-a-letter-falls}

Ở B1, bạn đã thấy một đơn vị của DNA gồm những gì: một phosphate, một đường và một base (@sec:dna-three-parts). Base treo vào đường chỉ bằng một liên kết đơn từ carbon đến nitơ. Ở A và G, đó là liên kết từ C1′ của đường đến N9 của base. Hãy nhìn xem điều gì xảy ra ở đó.

::: figure fig:dmg-off-falls {fig=b3-05-off-falls-a-purine width=1}
Một purine rời đi. Một proton đậu lên N7, và liên kết với đường mở ra. Đường mang dấu cộng trong chốc lát, oxygen của vòng chia sẻ dấu cộng ấy, và nước gắn vào. Liên kết chấm chấm là liên kết bị đứt.
:::

Trước hết, một proton đậu lên nitơ N7 của base. Bây giờ base kéo mạnh hơn vào cặp electron buộc nó với đường, và cuối cùng nó rời đi cùng cặp ấy. Thứ ở lại là một đường có dấu cộng ở C1′. Oxygen của vòng giúp một tay, vì nó góp chung một cặp electron của riêng nó. Rồi nước gắn vào, và đường có một nhóm OH ở nơi trước đó là chữ. Bản thân mạch vẫn còn nguyên. Nó chỉ có một chỗ không viết gì.

Từ hình này suy ra hai điều. *Acid làm nó nhanh hơn*, vì bước đầu tiên cần một proton. *Purine rụng thường hơn C và T*. Hai vòng của chúng giữ các electron tốt hơn khi chúng rời đi.

Và đường trống ấy không nằm yên. Vòng của nó có thể mở thành một mạch hở với một nhóm CHO ở C1′. Bên cạnh một nhóm như thế, một proton dễ rời đi, và rồi phosphate ở C3′ cũng có thể rời đi. Vì vậy một chữ bị mất về sau thường kết thúc bằng một vết cắt trong mạch.

::: definition def:dmg-dna-damage (Tổn thương DNA) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Tổn thương DNA** là một biến đổi hoá học mà sau đó một chỗ trong DNA không còn là một trong bốn chữ A, C, G và T trên một mạch không đứt. Một cái dấu do chính tế bào đặt lên một chữ thì không phải là tổn thương.
:::

Có một trường hợp nằm giữa hai bên. Hai chữ lành có thể đứng đối diện nhau mà không khớp, như T và G. Không chữ nào bị tổn thương, nhưng cặp thì sai, và tế bào cũng sửa cả cặp ấy.

::: figure fig:dmg-five-kinds {fig=b3-05-five-kinds-of-damage width=1}
Năm loại tổn thương, mỗi loại ở cạnh liên kết hoặc nguyên tử đã thay đổi. Đường được vẽ thành một hình năm cạnh nhỏ.
:::

@fig:dmg-five-kinds cho thấy năm loại của chương này. Ở loại thứ nhất, liên kết từ đường đến base đã mất. Ở loại thứ hai, C đã mất nhóm $\ce{NH2}$ của nó. Ở loại thứ ba, G có thêm một oxygen. Ở loại thứ tư, hai chữ cạnh nhau bị buộc vào nhau. Ở loại thứ năm, chính mạch bị cắt. Hãy để ý điểm chung của chúng: một nhà hoá học thấy được từng loại mà không cần đọc văn bản. Điều này sẽ quan trọng ở @sec:dmg-cut-fill-close.

## Hiếm với một chữ, thường với tất cả {#sec:dmg-rare-and-common}

Bao lâu thì một chữ rụng? Ở đây bạn phải tách hai câu hỏi. *Một* chữ chờ bao lâu? Trong *một tế bào* thì bao nhiêu chữ rụng?

::: example ex:dmg-one-letter-one-cell (Một chữ, một tế bào)
Một tế bào người có khoảng 6,2 nghìn triệu cặp, và mỗi cặp có một purine. Chừng 5000 purine trong số đó rụng trong một ngày. Vậy với một purine, xác suất trong một ngày là
$$ k = \frac{5000}{\qty{6.2}{} \times 10^{9}} = \qty{8.1}{} \times 10^{-7}\ \text{trong một ngày}. $$
Sự rụng là một phản ứng bậc một, và chu kì bán huỷ của nó là
$$ t_{1/2} = \frac{\ln 2}{k} = \frac{\qty{0.693}{}}{\qty{8.1}{} \times 10^{-7}} = \qty{8.6}{} \times 10^{5}\ \text{ngày} = 2350\ \text{năm} . $$

*Trong một đời người.* Một chữ mà bạn canh chừng suốt 80 năm sẽ ở lại với xác suất 98 phần trăm. Vậy mà trước ngày mai, tế bào của bạn vẫn mất 5000 chữ.
:::

::: example ex:dmg-three-minutes (Ba phút ấy)
Trong lúc bạn đọc một trang thì là bao nhiêu? Trong một giờ có 5000/24 = 208 purine rụng, và trong ba phút là một phần hai mươi của số đó, tức là 10. Cứ 17 giây có một chữ rụng.
:::

Trong công thức, ta lấy $n$ chỗ và một hằng số tốc độ $k$ cho một chỗ. Chừng nào $kt$ còn nhỏ thì số chữ bị mất là
$$ N = n\,k\,t . $$ {#eq:dmg-letters-lost}
Trong đó không có gì khác nữa. Một $k$ nhỏ và một $n$ lớn làm thành một $N$ vừa vừa, và gần như mọi thứ trong chương này xoay quanh điều đó.

::: figure fig:dmg-rate-and-count {fig=b3-05-rate-and-count width=1}
Bạn chờ bao lâu thì có một purine rụng, ở một chữ, ở một gen dài 1431 cặp và ở cả một tế bào. Mỗi nấc của thang là mười lần. Tính từ 5000 trong một ngày.
:::

@fig:dmg-rate-and-count cho thấy các thời gian chờ. Trung bình bạn chờ 3400 năm với một chữ, khoảng 2,4 năm với gen insulin và 17 giây với cả tế bào. Liên kết thì như nhau ở cả ba hàng. *Một con số cho một phân tử không nói cho bạn điều gì về một tế bào, cho đến khi bạn đếm.*

## C thành U {#sec:dmg-c-becomes-u}

Việc thứ hai của nước để chữ ở lại trên đường và làm thay đổi điều nó nói. C có một nhóm $\ce{NH2}$ ở C4. Nước gắn vào carbon này. Trong chốc lát, C4 có bốn liên kết đơn. Hai proton đổi chỗ, rồi ammonia rời đi.

::: figure fig:dmg-c-becomes-u {fig=b3-05-c-becomes-u width=1}
Từ C đến U trong ba bức hình. Nước gắn vào phía C=N của vòng ở C4, hai proton di chuyển, và ammonia đi mất. Các nguyên tử thay đổi thì có màu.
:::

$$ \ce{C4H5N3O + H2O -> C4H4N2O2 + NH3} $$

Hãy so với một ester hay một amide. Một nguyên tử có hai cặp electron của riêng nó đi đến, một nhóm rời đi, và nhóm C=O lại có mặt. Sản phẩm là U. Trong RNA, nó sẽ là một chữ như mọi chữ khác. Trong DNA, nó là một kẻ lạ ghép đôi với A, ở nơi C đã ghép đôi với G.

Việc này nhanh đến đâu? Một nhóm ở Bắc Carolina đã nung các dung dịch của base C trong ống kín đến khoảng 90 đến 200 °C, ở đó người ta không phải chờ hàng thế kỉ. Từ đường thẳng qua các điểm của mình, họ tính ra $\qty{1.6e-10}{s^{-1}}$ ở 25 °C, cho base trong nước ở pH 7 [@lewis2016]. Trong một mạch đơn DNA, nó chậm đi khoảng một nửa. Trong một mạch kép, nó chậm hơn thế trên một trăm lần. Vì sao chuỗi xoắn lại che chở được một chữ? Chỗ mà nước phải gắn vào nằm ở bên trong, giữa hai chữ bên cạnh và sát chữ bạn của nó.

Bây giờ hãy đếm như lúc trước. Theo đường thẳng của bài báo, một C trong mạch kép chờ lâu hơn $3{,}3 \times 10^{11}$ giây ở 37 °C. Một tế bào có khoảng 2,5 nghìn triệu C. Vậy trong một ngày có nhiều nhất khoảng 660 chữ trong số đó thành U. Nếu DNA nằm mở thành mạch đơn thì sẽ nhiều gấp một trăm lần. Vậy chuỗi xoắn không chỉ mang một lời nhắn. Nó còn giữ nước ở bên ngoài.

## Cái lạnh làm gì {#sec:dmg-in-the-cold}

Bài báo cho thêm một con số, và với nó bạn trả lời được câu hỏi lúc đầu. Enthalpy hoạt hoá là 23,4 kcal/mol, tức là 98 kJ/mol. Phương trình Eyring (@law:pas-eyring) nói tốc độ phụ thuộc vào nó như thế nào.

::: example ex:dmg-in-the-cold (Tủ lạnh và băng)
Viết phương trình Eyring cho hai nhiệt độ rồi chia cho nhau. Thừa số chưa biết của entropy biến mất:
$$ \frac{k_1}{k_2} = \frac{T_1}{T_2}\,\exp\left[-\frac{\Delta H^\ddagger}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)\right] . $$

*Tủ lạnh.* Lấy $T_1 = \qty{277.15}{K}$, $T_2 = \qty{310.15}{K}$ và $\Delta H^\ddagger = \qty{97900}{J/mol}$. Ngoặc bằng $\qty{3.84e-4}{K^{-1}}$ nhân $\qty{11776}{K}$, tức là 4,52. Vậy $k_1/k_2 = 0{,}894 \times \mathrm{e}^{-4{,}52} = 0{,}0097$. Ở 4 °C, sự biến đổi chậm hơn 103 lần.

*Băng.* Với $T_1 = \qty{253.15}{K}$, cùng cách ấy cho kết quả chậm hơn 6300 lần.
:::

Bạn đã đoán 2 hay 10? Nhiều phản ứng trong bếp chậm đi hai hay ba lần khi giảm 10 độ. Phản ứng này có một ngọn đèo cao hơn, và ở gần nhiệt độ phòng, cứ giảm 10 độ thì nó chậm đi khoảng bốn lần. Ba bước như thế cho một hệ số khoảng 65, và tủ lạnh còn lạnh hơn thế một chút.

Con số cho băng cần một lời cảnh báo. Định luật biết nóng và lạnh, nhưng không biết rằng nước đóng băng. Trong băng, các phân tử không đi lại tự do được, và giữa các tinh thể có thể còn một ít nước mặn. Vì vậy hãy đọc 6300 là "hàng nghìn lần", đừng coi nó là một phép đo.

::: figure fig:dmg-slide-temperature {fig=b3-05-slide-the-temperature width=1 interactive=cold-slows-water}
C thành U chậm hơn ở 37 °C bao nhiêu lần. Đường này được tính với $\Delta H^\ddagger = \qty{98}{kJ/mol}$. Dưới 0 °C nó được vẽ đứt nét, vì chưa ai hỏi định luật về băng.
:::

Đây là lí do phòng thí nghiệm giữ DNA trong lạnh, và là lí do người ta tìm thấy DNA cổ trong đất lạnh. Trong xương của moa, một loài chim lớn đã tuyệt chủng của New Zealand, các mẩu dài 242 cặp có chu kì bán huỷ 521 năm [@allentoft2012]. DNA cổ nhất đọc được tính đến năm 2022 lấy từ đất đóng băng ở phía bắc Greenland. Nó khoảng hai triệu năm tuổi, và các mẩu của nó ngắn [@kjaer2022]. Trong phần bài tập, bạn sẽ tìm ra vì sao cả hai điều ấy phải như vậy.

## Vì sao là T chứ không phải U {#sec:dmg-why-t}

Tập B1 đã hỏi vì sao kho lưu trữ có T ở nơi lời nhắn có U (@sec:dna-t-instead-of-u). Bây giờ bạn có con số đi cùng câu trả lời. Trong mỗi tế bào, mỗi ngày có đến vài trăm lần một C biến thành U.

::: figure fig:dmg-why-t {fig=b3-05-why-t-and-not-u width=1}
Bên trái là DNA như nó vốn có. Một U là một kẻ lạ, và có thể tìm ra nó. Bên phải là một DNA tự đặt ra, viết U thay cho T. Chữ U mới trông giống mọi chữ U khác.
:::

Hãy nhìn bên phải của @fig:dmg-why-t. Nếu DNA viết U thay cho T, một enzyme đi tìm U sẽ gặp nó ở khoảng ba trong mười chỗ. Nó không phân biệt được một U đúng với một C hỏng. Nhờ nhóm methyl của T, mỗi chữ đúng mang một con dấu, và *mọi U trong DNA đều là một lỗi*. Một enzyme có thể lấy hết chúng ra mà không cần đọc một từ nào của văn bản.

Phương án này có một chỗ yếu. Tế bào đặt một nhóm methyl lên một số C của mình, phần lớn là ở nơi có một G theo sau. Đó là một cái dấu dành cho việc đọc, và bạn đã gặp nó ở @sec:pkg-methyl. Nước biến một chữ như thế thành cái gì?

::: check chk:dmg-methyl-c
::: figure fig:dmg-check-methyl-c {fig=b3-05-check-methyl-c width=1}
Chữ C, và cùng chữ ấy với một nhóm methyl ở C5.
:::

1. Nước gắn vào C4 của chữ bên phải trong @fig:dmg-check-methyl-c, và ammonia rời đi. Hãy vẽ sản phẩm. Tên nó là gì?
2. Sản phẩm thứ nhất, U, có thể bị nhận ra là kẻ lạ. Sản phẩm thứ hai có bị nhận ra không?
3. Sau khi biến đổi, chữ này vẫn đứng đối diện G. Ở chỗ này cái gì sai: một chữ, hay một cặp?
:::
