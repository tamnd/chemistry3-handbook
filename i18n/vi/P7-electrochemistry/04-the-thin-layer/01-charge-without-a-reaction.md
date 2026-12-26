---
title: Điện tích mà không có phản ứng
source: content/P7-electrochemistry/04-the-thin-layer/01-charge-without-a-reaction.md
source_hash: 0a07a568
translator: agent:vi-2026-12
reviewed_by: ""
---

Một lá platinum đứng trong nước có một ít muối. Một điện cực thứ hai, thật lớn, khép kín mạch. Bạn chờ cho đến khi không còn dòng điện. Rồi bạn đẩy điện áp của lá lên 50 mV và giữ ở đó. Dòng điện vọt lên rồi giảm xuống. Sau vài phần nghìn giây nó biến mất, và trên lá không có gì thay đổi. Không có kim loại nào tan, cũng không có khí bay ra. Điện tích đã đi đâu?

## Một dòng điện tự dừng {#sec:lay-a-current-that-ends}

Hãy theo dõi nó từ cả hai phía. Trong dây dẫn, electron rời khỏi lá. Bây giờ lá thiếu một ít electron, nên nó tích điện dương. Trong nước, các ion âm đi về phía lá và các ion dương đi ra xa. Chúng dừng lại ở gần kim loại, vì không có gì lấy chúng vào. Một ion perchlorate không nhường electron của mình ở điện áp này. Vậy là ở một bên ranh giới có điện tích dương, còn ở bên kia có chừng ấy điện tích âm. *Không một electron nào đã qua ranh giới.*

::: figure fig:lay-charge-without-reaction {fig=p7-04-charge-without-reaction width=1}
Cùng nửa mili giây ấy, vẽ ba lần. Bên trái: cái pin. Ở giữa: ranh giới với điện tích ở hai bên. Bên phải: dòng điện vọt lên rồi tắt dần. Tính cho 10 ôm và 20 µF.
:::

Dù vậy, một ampe kế mắc trên dây vẫn chỉ một dòng điện thật. Electron chuyển động trong kim loại, ion chuyển động trong nước, và ở giữa thì điện tích dồn lại ở hai bên. Bạn đã biết điều này từ tụ điện trong một mạch dây dẫn. Ở đó cũng có dòng điện chạy, dù không có gì đi qua khe.

::: figure fig:lay-no-electron-crosses {fig=p7-04-no-electron-crosses width=1}
Ranh giới trước và sau bước nâng điện áp. Bốn electron đã đi ra theo dây dẫn. Hai ion âm đã đến sát tường, và hai ion dương đã rời khỏi đó. Các ion mặc áo nước của mình. Không theo tỉ lệ.
:::

::: definition def:lay-double-layer (Lớp điện kép) {lean="none: một định nghĩa"}
Điện tích ở mặt ngoài của một điện cực, cùng với các ion trước mặt nó mang điện tích ngược dấu, gọi là **lớp điện kép**. Gọi điện tích trên kim loại, tính cho mỗi đơn vị diện tích, là $\sigma$. Lớp trong nước có điện tích $-\sigma$.

Độ dốc của điện tích này theo thế của điện cực là **điện dung của lớp điện kép**:
$$ C_\mathrm{d} = \frac{\mathrm{d}\sigma}{\mathrm{d}E}. $$ {#eq:lay-capacitance}
Đơn vị của nó là F/m². Các nhà điện hoá dùng µF/cm², và 1 µF/cm² bằng 0,01 F/m².
:::

Định nghĩa lấy độ dốc, chứ không lấy điện tích chia cho điện áp. Với một tụ điện bằng màng nhựa, hai cách cho cùng một số. Ở đây thì không, vì độ dốc thay đổi theo điện áp. Chính sự thay đổi này là đề tài của cả chương.

## Ít đến đâu, và gần đến đâu {#sec:lay-how-little}

::: example ex:lay-field (Một điện trường mạnh)
Điện trường trong lớp lớn bao nhiêu khi 0,5 V nằm trên khoảng 0,3 nm, cỡ của một phân tử nước?

*Lời giải.* $0{,}5/(0{,}3\times10^{-9}) = \qty{1.7e9}{V/m}$.

*Ở trong phòng thì phải làm thế nào?* Muốn có điện trường như vậy giữa hai bản cực cách nhau 1 cm, bạn cần 17 triệu vôn.
:::

Đó là lí do hoá học xảy ra ở điện cực. Không có máy nào trong phòng thí nghiệm tạo được điện trường như thế trên một khe rộng. Một cái pin nhỏ cho ta điện trường ấy mà chẳng tốn gì, vì khe của nó quá hẹp. Điện trường mạnh như vậy kéo mọi liên kết đứng trong đó. Chương 7 biến điều này thành một định luật.

Còn điện tích thì sao? Với 20 µF/cm², một bước 0,1 V đưa 2 µC lên mỗi xentimét vuông. Đó là một electron cho mỗi 8 nm² bề mặt. Khoảng một trăm nguyên tử kim loại chia nhau một electron thừa hoặc thiếu. Điện trường mạnh nhất trong nhà lại thuộc về một điện tích nhỏ.

## Mất bao lâu {#sec:lay-how-long}

Các ion phải đi qua nước để đến bức tường, và nước có điện trở $R$. Một tụ điện nạp qua một điện trở cần thời gian $RC$. Trong thời gian ấy dòng điện giảm còn 37 phần trăm, và sau năm lần như thế thì còn chưa đến 1 phần trăm:
$$ I = \frac{\Delta E}{R}\,\mathrm{e}^{-t/(RC)}. $$ {#eq:lay-fade}
Ở đây $C$ là điện dung của cả bề mặt, nên $C = C_\mathrm{d}A$.

::: example ex:lay-how-fast (Hai phần mười mili giây)
Một lá 1 cm² có 20 µF. Nước giữa hai điện cực có 10 ôm. Lớp điện kép cần bao lâu?

*Lời giải.* $RC = 10 \times 20\times10^{-6} = \qty{0.2}{ms}$. Sau 1 ms thì lớp đã đầy.

*Dòng điện lúc đầu và lúc cuối.* Một bước 50 mV bắt đầu với $0{,}050/10 = \qty{5}{mA}$. Sau 1 ms còn 0,03 mA.
:::

Một phản ứng thì khác. Nếu lá đứng trong một dung dịch có chất nhường electron, dòng điện sẽ không về 0. Nó sẽ dừng ở mức ứng với tốc độ của phản ứng. Vậy phép thử thứ nhất là chờ (@fig:lay-filling-or-reacting).

::: figure fig:lay-filling-or-reacting {fig=p7-04-filling-or-reacting width=1}
Hai dòng điện sau cùng một bước 50 mV. Một dòng nạp đầy lớp rồi dừng. Dòng kia bắt đầu y như thế, rồi cứ chạy tiếp vì electron đi qua ranh giới. Phần đều đặn 1 mA là số tự nghĩ ra. Hình tính ra.
:::

Phép thử thứ hai dùng khi bạn thay đổi điện áp một cách chậm rãi. Hãy nâng $E$ với tốc độ đều $v$, tính bằng vôn trên giây. Với mỗi vôn, lớp cần điện tích $C$, nên dòng nạp là
$$ I = C\,v. $$ {#eq:lay-scan}
Đi nhanh gấp đôi thì dòng nạp lớn gấp đôi. Quay ngược lại thì nó đổi dấu. Còn một phản ứng chậm chẳng để ý bạn thay đổi điện áp nhanh hay chậm. Ở Chương 10, đường này sẽ nằm dưới mọi đường cong.

::: figure fig:lay-check-which-current {fig=p7-04-check-which-current width=1}
Ba đường ghi cho câu hỏi dưới đây. Trong mỗi đường, điện áp tăng với tốc độ 10 mV/s rồi 40 mV/s, và dòng điện được vẽ theo thời gian. Các số là tự nghĩ ra.
:::

::: check chk:charge-without-a-reaction
1. Hãy nhìn @fig:lay-check-which-current. Ở đường nào một lớp đang được nạp, ở đường nào một phản ứng đang chạy, và ở đường nào cả hai cùng xảy ra?
2. Một người bạn nói: "Có dòng điện chạy qua pin, vậy theo định luật Faraday phải có một chất nào đó sinh ra." Từ nào sai?
3. Bạn làm lá lớn gấp đôi. Điện trở của nước giảm còn một nửa. Thời gian $RC$ thay đổi thế nào?
4. Trên nhãn một tụ điện màng nhựa có thể ghi 250 V. Không lớp nào ở mặt kim loại trong nước có được cái nhãn như thế. Bạn đoán được vì sao không? (Cuối chương ta sẽ trở lại câu này.)
:::
