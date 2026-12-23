---
title: Khi hơi bốc cháy
source: content/F2-laboratory-practice-and-safety/02-reading-the-label/04-when-a-vapour-burns.md
source_hash: fb220905
translator: agent:vi-2026-12
reviewed_by: ""
---

Ngọn nến cháy, và sáp nến là chất rắn. Nhưng ngọn lửa đứng phía trên sáp mà không chạm vào sáp. Thứ đang cháy ở đó là một chất khí.

Mọi chất lỏng có hình ngọn lửa trên nhãn cũng thế. Chất lỏng không cháy. Không khí phía trên nó cháy, nếu trong đó có đủ hơi, và có đủ hay không là chuyện của nhiệt độ.

## Loãng quá, đặc quá {#sec:lbl-too-thin-too-rich}

Hãy nghĩ đến một cái chai đậy kín, chứa ethanol đến nửa chai. Có những phân tử rời chất lỏng và có những phân tử quay về, cho đến khi không khí trong chai chứa được nhiều nhất chừng nào ở nhiệt độ ấy thì chứa chừng ấy. Phần áp suất mà chúng tạo ra là áp suất hơi. Ở 20 °C, áp suất hơi của ethanol là 5,8 kPa [@pubchem2026, compound 702]. Không khí bình thường có áp suất 101,3 kPa. Vậy cứ 100 phân tử phía trên chất lỏng thì có khoảng 6 phân tử ethanol.

::: figure fig:lbl-air-over-a-liquid {fig=f2-02-air-over-a-liquid width=1}
Một trăm phân tử của không khí phía trên ethanol, ở hai nhiệt độ. Xanh: ethanol. Xám: nitrogen, oxygen và phần còn lại của không khí. Các phân tử được vẽ to hơn thật rất nhiều, và chỉ có số lượng là đúng.
:::

@fig:lbl-air-over-a-liquid so một ngày lạnh với một ngày nóng. Ở 5 °C thì trong 100 có 2, và ở 30 °C thì có 10. Căn phòng nóng thêm 25 độ, còn không khí chứa hơi nhiều gấp khoảng năm lần. Áp suất hơi không tăng đều bước với nhiệt độ. Nó chạy vượt lên trước.

Trong 100 có 2 thì đã đủ để cháy chưa? Một phân tử đang cháy phải làm nóng các phân tử bên cạnh cho đến khi chúng cũng cháy. Nếu phân tử tiếp theo ở quá xa, ngọn lửa tắt. Nếu có quá nhiều hơi thì lại quá ít oxygen, và lửa cũng tắt.

::: definition def:lbl-flammable-range (Khoảng bắt cháy) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Khoảng bắt cháy** của một hơi nằm giữa hai số phần trăm thể tích trong không khí. Dưới *giới hạn dưới*, hỗn hợp quá loãng và không giữ được ngọn lửa. Trên *giới hạn trên*, hỗn hợp có quá nhiều hơi và quá ít không khí.
:::

Các giới hạn có được từ thí nghiệm, và phiếu an toàn hoá chất ghi chúng ở phần 9.

| Chất lỏng | Áp suất hơi ở 20 °C | Phần hơi trong không khí phía trên | Giới hạn dưới | Giới hạn trên |
| --- | --- | --- | --- | --- |
| diethyl ether | 58,6 kPa | 58 % | 1,9 % | 36 % |
| acetone | 24 kPa | 24 % | 2,5 % | 12,8 % |
| hexane | 17 kPa | 17 % | 1,1 % | 7,5 % |
| ethyl acetate | 10 kPa | 9,9 % | 2,2 % | 11,5 % |
| ethanol | 5,8 kPa | 5,7 % | 3,3 % | 19 % |
| acetic acid | 1,5 kPa | 1,5 % | 4,0 % | 19,9 % |

Áp suất và các giới hạn lấy từ cơ sở dữ liệu [@pubchem2026, compounds 3283, 180, 8058, 8857, 702 and 176], còn phần hơi được tính riêng cho bảng này.

::: example ex:lbl-full-of-vapour (Vượt giới hạn bao xa?)
Một chai acetone đứng trong phòng ở 20 °C. Không khí phía trên chất lỏng vượt giới hạn dưới bao nhiêu lần?

Áp suất hơi là 24 kPa, nên phần hơi là
$$ \frac{\qty{24}{kPa}}{\qty{101.3}{kPa}} = \qty{0.24}{} = 24\,\%. $$
Giới hạn dưới là 2,5 %. Lấy phần hơi trước khi làm tròn, 23,7 %, ta có $23{,}7 / 2{,}5 = 9{,}5$ lần. Với ethanol, phần hơi là 5,7 % và giới hạn là 3,3 %, tức là 1,7 lần.

Bây giờ hãy nhìn giới hạn trên. Với acetone thì đó là 12,8 %, mà 24 % lớn hơn. Vậy không khí *bên trong* cái chai đậy kín quá đặc hơi để cháy. Thế thì chai để hở có an toàn không? Không. Ở miệng chai, hơi gặp không khí mới. Trên đường từ 24 % xuống đến không còn gì, nó phải đi qua mọi số phần trăm giữa 12,8 và 2,5, và ở đó nó cháy được.
:::

## Nhiệt độ bắt đầu cháy {#sec:lbl-where-it-starts}

::: definition def:lbl-flash-point (Điểm chớp cháy) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Điểm chớp cháy** của một chất lỏng là nhiệt độ thấp nhất mà ở đó không khí phía trên chứa đủ hơi để bắt cháy từ một ngọn lửa.
:::

Ở điểm chớp cháy, một ngọn lửa nhỏ chạy lướt trên chất lỏng rồi có thể tắt ngay. Chất lỏng chỉ cho vừa đủ hơi cho một lần chớp. Nóng thêm vài độ nữa thì lửa cháy tiếp.

Vậy bạn so sánh hai nhiệt độ, nhiệt độ của chất lỏng và điểm chớp cháy của nó. Nếu chất lỏng nóng hơn thì một ngọn lửa hay một tia lửa là đủ. @fig:lbl-flash-points-on-a-scale đặt tám chất lên cùng một nhiệt kế. Chất nào bạn không muốn để gần ngọn nến?

::: figure fig:lbl-flash-points-on-a-scale {fig=f2-02-flash-points-on-a-scale width=1}
Tám điểm chớp cháy, đo trong cốc kín, theo các thẻ an toàn trong cơ sở dữ liệu [@pubchem2026], và một căn phòng ở 20 °C. Mọi thứ bên trái vạch của căn phòng đều có thể bắt cháy trong phòng này.
:::

Bây giờ bạn trả lời được câu hỏi ở đầu chương. Acetone có điểm chớp cháy −18 °C. Căn phòng nóng hơn 38 độ, nên hơi có thể bắt cháy từ ngọn lửa. Acetic acid chưa pha loãng có điểm chớp cháy 39 °C, và ở 20 °C thì phía trên nó có quá ít hơi. Câu trả lời là: chỉ có acetone.

Nhưng hãy để ý mấy chữ "ở 20 °C". Trên bếp điện, hay trên một cái bàn sẫm màu giữa nắng hè, acid ấy có thể vượt quá 39 °C, và khi đó câu trả lời sẽ khác. Điểm chớp cháy là tính chất của chất lỏng. Có cháy hay không là chuyện của ngày hôm ấy.

Cũng đừng đọc điểm chớp cháy như một lời hứa. Miếng vải, sợi bấc hay màn sương mịn có thấm chính chất lỏng ấy có thể cháy ngay trong căn phòng lạnh hơn điểm chớp cháy. Ở mỗi chỗ có ít chất lỏng đến nỗi chính ngọn lửa làm nó nóng lên.

@fig:lbl-flash-and-room đặt chất lỏng và ngày hôm ấy vào cùng một hình.

::: figure fig:lbl-flash-and-room {fig=f2-02-flash-and-room width=1 interactive=flash-and-room}
Không khí phía trên năm chất lỏng vượt giới hạn dưới bao nhiêu lần, ở mỗi nhiệt độ. Ở độ cao 1, không khí vừa đủ hơi. Các đường được tính từ áp suất hơi ở 20 °C và nhiệt độ sôi. Các vòng là điểm chớp cháy đo được, còn vạch thẳng đứng là căn phòng.
:::

Chỗ một đường cắt độ cao 1 là chỗ không khí vừa đủ hơi. Điểm chớp cháy phải nằm ở đó, và quả thật các vòng nằm gần những chỗ cắt. Với acetone, đường tính ra cắt sớm khoảng 5 độ, và với hexane thì khoảng 11 độ. Hơi thật gần một bề mặt thật không trộn đều như trong phép tính này. Dù vậy, hai con số lấy từ một bảng đã cho bạn biết gần đúng chỗ bắt đầu cháy.

::: example ex:lbl-flash-from-pressure (Tính điểm chớp cháy của ethanol từ áp suất hơi)
Một sổ tay cho ethanol 1,00 kPa ở −7 °C và 10,0 kPa ở 29,2 °C [@pubchem2026, compound 702]. Giới hạn dưới là 3,3 %. Ở nhiệt độ nào thì không khí vừa đủ hơi?

Áp suất ta cần là 3,3 % của 101,3 kPa, tức là 3,34 kPa. Logarit của áp suất hơi gần như là một đường thẳng nếu vẽ theo $1/T$, với $T$ tính bằng kelvin. Vậy ta lấy hai điểm rồi đi dọc theo đường ấy, như trong @fig:lbl-ln-p-line.

| $T$ | $1/T$ | $\ln (p/\text{kPa})$ |
| --- | --- | --- |
| 266,15 K | 0,003757 K⁻¹ | 0 |
| 302,35 K | 0,003307 K⁻¹ | 2,303 |

Logarit của 3,34 là 1,207. Như thế là $1{,}207/2{,}303 = 0{,}524$ quãng đường từ điểm thứ nhất đến điểm thứ hai. Hai giá trị của $1/T$ cách nhau 0,000450 K⁻¹, và ta đi cùng một phần của quãng ấy:
$$ \frac{1}{T} = \qty{0.003757}{K^{-1}} - \qty{0.524}{} \cdot \qty{0.000450}{K^{-1}} = \qty{0.003521}{K^{-1}}, $$
vậy $T = \qty{284}{K}$, hay khoảng 11 °C.

Các giá trị đo được nằm giữa 12 °C và 14 °C. Phép tính cho số thấp hơn từ một đến ba độ. Khi phải quyết định thì lệch về phía ấy là lệch về phía an toàn.
:::

::: figure fig:lbl-ln-p-line {fig=f2-02-ln-p-line width=0.85}
Đường thẳng của ethanol. Hai chấm là các giá trị của sổ tay. Lối đi đến điểm chớp cháy bắt đầu từ giới hạn, trên trục bên trái.
:::

## Hơi biết đi {#sec:lbl-vapour-travels}

::: figure fig:lbl-three-views-vapour {fig=f2-02-three-views-vapour width=1}
Acetone trong một cái đĩa để hở, nhìn theo ba cách. Các phân tử không vẽ đúng tỉ lệ. Trong chất lỏng thật chúng ở sát nhau hơn, còn trong không khí thật thì chúng cách nhau xa hơn nhiều.
:::

Trên bàn, bạn chẳng thấy gì cả. Cái đĩa đứng đó, chất lỏng vơi dần, và có mùi. @fig:lbl-three-views-vapour cho thấy điều mắt bỏ sót: lúc nào cũng có những phân tử rời chất lỏng, và chúng không ở lại phía trên đĩa.

Chúng đi đâu? Phân tử acetone có khối lượng mol 58 g/mol, còn không khí trung bình là 29 g/mol. Vậy hơi acetone nặng gấp đôi không khí. Hỗn hợp phía trên chất lỏng, có 24 % hơi, vẫn nặng gấp khoảng 1,2 lần không khí. Trong căn phòng lặng gió, nó chìm xuống. Nó tràn qua mép bàn rồi chảy dọc theo sàn, hơi giống nước, và có thể đến một chỗ có lửa. Khi ấy ngọn lửa chạy ngược suốt con đường, xuyên qua đám hơi, về đến cái chai đang mở. Thẻ an toàn của acetone có một dòng cho chuyện này: "có thể bắt cháy từ xa" [@pubchem2026, compound 180].

::: figure fig:lbl-vapour-runs-low {fig=f2-02-vapour-runs-low width=1}
Hơi nặng hơn không khí, vẽ màu xanh để bạn nhìn thấy. Trong căn phòng thật thì không nhìn thấy nó, và trên đường đi nó còn trộn với không khí.
:::

Vì thế nhà hoá học đang mở chai thì nhìn khắp cả phòng tìm thứ gì nóng, chứ không chỉ nhìn trên bàn. Đó cũng là một quy tắc tốt ở nhà: nước tẩy sơn móng tay có acetone thì không mở trong căn phòng đang thắp nến hay đang đun bếp gas.

Cần bao nhiêu chất lỏng? Ít hơn bạn tưởng.

::: example ex:lbl-one-millilitre (Vì sao cái can rỗng không rỗng)
Đây là một phép tính trên giấy. Một cái can 5 L đã đổ hết, và bên trong còn lại 1,0 mL acetone. Toàn bộ chỗ ấy bay hơi. Ở 20 °C, phần hơi trong can là bao nhiêu?

Khối lượng riêng là 0,79 g/mL nên khối lượng là 0,79 g, và với 58,1 g/mol thì
$$ n = \frac{\qty{0.79}{g}}{\qty{58.1}{g/mol}} = \qty{0.0136}{mol}. $$
Ở 20 °C và áp suất bình thường, một mol khí chiếm 24,1 L. Vậy hơi chiếm $\qty{0.0136}{mol} \cdot \qty{24.1}{L/mol} = \qty{0.33}{L}$. Trong 5 L, đó là 0,33 phần của 5, hay 6,5 %.

Khoảng bắt cháy của acetone đi từ 2,5 % đến 12,8 %, và 6,5 % nằm ở giữa. Vậy cái can "rỗng" chứa đầy một hỗn hợp cháy được. Một mililit chỉ là khoảng hai mươi giọt. Can đầy có ít chỗ cho hỗn hợp như thế hơn can rỗng nhiều.
:::

Vì vậy can rỗng vẫn giữ nguyên nhãn, và ta đối xử với nó như với can đầy cho đến khi có người xử lí xong. Làm việc ấy thế nào thì thuộc về Chương 13.

## Bảy tuần của năm 2014 {#sec:lbl-seven-weeks}

Có lẽ bạn đã xem những đoạn phim trong đó ngọn lửa đổi màu nhờ một muối. Bộ sách này có một quy tắc: không chỉ cách làm chuyện ấy với một chất lỏng đang cháy. Đây là lí do.

::: figure fig:lbl-seven-weeks-in-2014 {fig=f2-02-seven-weeks-in-2014 width=1}
Ba tai nạn với cùng một chất lỏng, theo báo cáo của Uỷ ban An toàn Hoá chất Hoa Kỳ [@csb2014].
:::

Mùa thu năm 2014, trong bảy tuần ở Hoa Kỳ, chuyện ấy hỏng ba lần: ở một bảo tàng, ở một trường học và ở một buổi họp của hướng đạo sinh [@csb2014]. Lần nào cũng có một người biểu diễn ngọn lửa methanol trước khán giả. Methanol là một alcohol có điểm chớp cháy thấp hơn nhiệt độ phòng [@pubchem2026, compound 887]. Lần nào cũng có thêm chất lỏng ra khỏi một cái chai lớn, ngay gần thứ đang cháy, và ngọn lửa chạy ngược vào chai. Lửa táp tới những người ngồi phía trước, mà giữa họ và cái bàn không có gì che chắn. Phần lớn những người bị thương còn trẻ.

Hãy nhìn chuyện này bằng con mắt của chương vừa rồi. Những sự việc nào đã có trên nhãn? Tất cả những gì bạn cần: hình ngọn lửa, từ "Nguy hiểm", câu "Hơi và chất lỏng rất dễ cháy". Bản báo cáo đòi những điều không thuộc về hoá học: không dùng chai lớn ở nơi chỉ cần một lượng nhỏ, có huấn luyện, có vách chắn giữa bàn và khán giả, và có người nghĩ kĩ trước khi làm. Ở Denver, người giáo viên không biết rằng có thể có đám cháy như thế, và chưa ai nói cho người ấy biết. Cái nhãn đã nói rồi. Chưa ai biến lời ấy thành kế hoạch.

::: check chk:when-a-vapour-burns
1. Điểm chớp cháy của ethyl acetate là −4 °C. Trong căn phòng lạnh 5 °C, hơi của nó có thể bắt cháy không? Còn hơi của ethanol, với điểm chớp cháy 12 °C, trong cùng căn phòng ấy?
2. Trong một cái chai đậy kín ở 20 °C, không khí phía trên hexane có 17 % hơi. Giới hạn trên là 7,5 %. Một người bạn nói: "Đặc hơi quá nên không cháy được, vậy tôi mở chai gần bếp cũng được." Người ấy quên mất điều gì?
3. Trong @fig:lbl-flash-and-room, chất lỏng nào chuyển từ "chưa đủ" sang "đủ" trong khoảng từ 30 °C đến 45 °C?
4. Một cái chai để mở trên bàn. Ngọn lửa gần nhất cách đó năm mét, trên sàn của phòng bên, và cửa đang mở. Vì sao như thế vẫn chưa đủ xa?
:::

Cái nhãn cho bạn biết loại tác hại. Tờ phiếu có các con số, còn bước cuối là của bạn: đặt con số ấy bên cạnh căn phòng của chính mình.
