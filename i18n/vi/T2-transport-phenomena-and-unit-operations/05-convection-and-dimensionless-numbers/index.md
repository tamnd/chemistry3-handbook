---
title: Đối lưu và các chuẩn số không thứ nguyên
source: content/T2-transport-phenomena-and-unit-operations/05-convection-and-dimensionless-numbers/index.md
source_hash: 0b79b237
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:cnv-opening-two-pots {fig=t2-05-opening-two-pots width=1}
Cùng một món súp, cùng một hình dạng, chiều dài gấp mười. Nồi nhỏ chứa 1 L, nồi lớn chứa 1000 L. Người được vẽ cùng tỉ lệ với nồi lớn.
:::

Một người nấu bếp có món súp không bao giờ cháy. Nồi chứa một lít, thỉnh thoảng lại lấy thìa khuấy một vòng. Rồi có hôm cần đến một nghìn lít. Nồi mới có cùng hình dạng, rộng gấp mười và cao gấp mười. Ngọn lửa bên dưới mạnh gấp nghìn lần, để mỗi lít vẫn nhận được bấy nhiêu nhiệt như trước. Vậy mà súp cháy.

Cái gì đã *không* lớn lên cùng với nồi? Hãy so hai cái nồi, từng dòng một.

| Đại lượng | Nồi nhỏ | Nồi lớn | Gấp mấy lần |
| --- | ---: | ---: | ---: |
| bề ngang và chiều cao | 10,8 cm | 108 cm | 10 |
| đáy | 92 cm² | 0,92 m² | 100 |
| thành và đáy | 461 cm² | 4,61 m² | 100 |
| súp | 1,0 L | 1000 L | 1000 |
| đáy cho mỗi lít | 92 cm² | 9,2 cm² | một phần mười |
| nhiệt qua mỗi cm² của đáy | 6 W | 60 W | 10 |
| thời gian để nhiệt vào đến giữa, khi súp đứng yên | 3 h | 12 ngày | 100 |

Súp tăng một nghìn lần, còn đáy chỉ tăng một trăm lần. Vì thế qua mỗi xentimét vuông phải có lượng nhiệt gấp mười. Chính giữa nồi cũng xa gấp mười. Công thức nấu vẫn thế, nhưng cái nồi đã là một cỗ máy khác.

::: figure fig:cnv-three-views-wall {fig=t2-05-three-views-wall width=1}
Nước chảy qua một bức vách ấm, nhìn theo ba cách. Bên trái là điều bạn thấy, ở giữa là điều chất lưu làm ở gần vách, bên phải là nhiệt độ. Các xoáy được vẽ bằng tay, còn đường cong thì được tính ra.
:::

Ở Chương 3, nhiệt đi qua những lớp đứng yên, và lớp nào dày bao nhiêu bạn đều biết. Ở đây nước chuyển động. Nó mang nhiệt đi trong các xoáy, và không ai nói được xoáy nào sẽ đi đâu. Nhưng có một điều giúp ta. Sát vách, nước gần như đứng yên, và lớp mỏng này giữ lại phần lớn nhiệt (@fig:cnv-three-views-wall). Biết lớp ấy dày bao nhiêu là biết mật độ dòng.

::: figure fig:cnv-look-here-first {fig=t2-05-look-here-first width=1}
Hãy nhìn vào đây trước. Một bức vách, một lớp mỏng đứng yên, và bên ngoài nó là nước, chỗ nào cũng cùng một nhiệt độ. Toàn bộ độ chênh nằm ở hai phía của lớp mỏng.
:::

Chương này có hai bước. Trước hết, lớp ấy được đặt tên, và bạn đo nó mà không cần thấy nó (@fig:cnv-look-here-first). Sau đó bạn sẽ hiểu vì sao chỉ vài con số không có đơn vị lại cho biết lớp ấy dày bao nhiêu, với nước, không khí và si-rô, trong ống nhỏ cũng như trong ống lớn.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói hệ số truyền nhiệt che giấu điều gì, đổi nó thành một màng rồi đổi ngược lại;
- nhận ra dòng chảy trong ống là êm hay rối;
- lập các chuẩn số của chương này thành những tỉ số, và nói mỗi số bằng một câu;
- đọc một hệ số từ đường cong đo được, và nói nó có thể sai đến đâu;
- đoán trước nhiệt từ lực ma sát, và sự bay hơi từ nhiệt;
- nói điều gì không thể giữ nguyên khi một cái bể lớn lên.

## Bạn đã sẵn sàng chưa?

1. Một lớp nước đứng yên dày 1,0 mm, hai mặt của nó chênh nhau 10 °C. Độ dẫn nhiệt của nước là 0,60 W/(m K). Mỗi giây có bao nhiêu nhiệt đi qua một mét vuông?
2. Trên một trục chia theo luỹ thừa của mười, số 30 nằm ở đâu: đúng giữa 10 và 100, hay hơi lệch về một phía?
3. Vế trái của một phương trình là một tốc độ. Vế phải là $x^2/D$, với $x$ tính bằng m và $D$ tính bằng m²/s. Phương trình ấy có thể đúng không?

Đây là câu trả lời. Ở câu 1 là $0{,}60\times10/0{,}0010$ = 6000 W/m². Ở câu 2, nó nằm gần giữa, vì căn bậc hai của 1000 là 32. Ở câu 3 thì không thể, vì vế phải là một khoảng thời gian. Nếu hai trong ba câu bạn trả lời được ngay, hãy đi tiếp. Nếu không, hãy đọc các khung sau.

> **Một lớp là một trở lực.** Mật độ dòng là độ chênh chia cho trở lực. Khi nhiệt đi qua một lớp dày $\delta$, trở lực của một mét vuông là $\delta/\lambda$. Các lớp nối tiếp thì trở lực cộng lại, và trở lực lớn nhất quyết định. Chương 3 nói điều này cho tường và cửa sổ, Chương 4 nói cho hơi nước trong không khí đứng yên.

> **Đơn vị kiểm tra phương trình.** Hai vế của một phương trình có cùng thứ nguyên (@law:uni-same-dimension). Bạn còn có thể dùng điều này để tìm ra công thức: thời gian lập từ một độ dài và một hệ số khuếch tán chỉ có thể là $x^2/D$, với một con số thuần tuý đứng trước (@sec:uni-time-from-a-unit).

## Chương này đứng ở đâu

Đây là chương cuối của phần thứ nhất. Bốn chương đầu có một lát mỏng, ba dòng truyền và những lớp đứng yên. Ở đây cả ba dòng truyền gặp một chất lưu chuyển động. Các hệ số của chương này đi vào mọi cỗ máy về sau: lực ma sát vào ống và bơm (Chương 6), $h$ vào thiết bị trao đổi nhiệt (Chương 7), và $k$ vào các tháp và màng lọc (Chương 10 và 12).

## Dự đoán

Một cái bể 1 L có cánh khuấy thì trộn đều sau vài giây. Bây giờ lấy một cái bể cùng hình dạng, chiều dài gấp mười. Cánh khuấy của nó nhận cùng một công suất *cho mỗi lít*. Lúc này trộn mất bao lâu?

- vẫn bấy nhiêu thời gian
- lâu gấp đôi
- lâu gấp khoảng năm lần
- lâu gấp một trăm lần

Hãy ghi một câu trả lời và một lí do. Lời giải ở @sec:cnv-what-stays, và đến lúc ấy bạn tự tính được.
