---
title: Lặng quá mức
source: content/P6-statistical-thermodynamics/08-solids-that-go-quiet/03-too-quiet.md
source_hash: e7bd0d01
translator: agent:vi-2026-12
reviewed_by: ""
---

Điểm lạnh nhất của kim cương đã không khớp. Đó chỉ là một điểm của một loạt đo cũ, và người ta có thể nhún vai. Vậy hãy đến với một chất rắn đã được đo rất sâu xuống vùng lạnh: đồng.

## Một phép thử không đạt {#sec:qui-too-quiet}

Hãy chốt bậc của đồng ở 100 K. Ở đó nhiệt dung là 16,0 J/(K mol), và như thế $\theta_\mathrm{E}$ = 236 K. Bây giờ đi xuống.

| $T$, K | từ một bậc, J/(K mol) | đo được, J/(K mol) | đo được / một bậc |
| ---: | -----------: | --------: | --------: |
| 100 | 16,0 | 16,0 | 1 |
| 50 | 5,04 | 6,12 | 1,2 |
| 20 | 0,0261 | 0,448 | 17 |
| 10 | 0,00000078 | 0,0486 | 62 000 |

Table: Đồng khi lạnh. "Đo được" là phần của các nguyên tử: phần nhỏ của electron đã được trừ đi như ở @sec:low-third-power. Các con số lấy từ [@nsrds1968].

::: figure fig:qui-too-quiet {fig=p6-08-too-quiet width=1}
Chấm: nhiệt dung của các nguyên tử trong đồng [@nsrds1968]. Đường rơi xuống: một bậc 236 K. Đường thẳng: luỹ thừa bậc ba của $T$. Trên cả hai trục, mỗi vạch lớn gấp mười lần vạch trước.
:::

Ở 10 K, mô hình sai đến 60 000 lần. Con số của nó từ đâu ra? Từ số mũ. Ở 10 K, bậc đầu tiên có giá 23,6 $kT$, nên trong $10^{11}$ lò xo chỉ sáu cái rời được mặt đất. Một tinh thể gồm toàn lò xo giống nhau thì ở 10 K sẽ gần như chết. Đồng thật cũng lặng đi, nhưng *từ từ*. Trong @fig:qui-too-quiet, các điểm của nó nằm trên một đường thẳng có độ dốc bằng ba.

Vậy trong đồng phải có những bậc giá thấp hơn 236 K rất nhiều. Chúng ở đâu?

::: pitfall pit:qui-good-fit (Khớp tốt ở sai chỗ)
Một bậc khớp với đồng từ 100 đến 300 K. Điều đó không làm nó thành một bức tranh đúng về tinh thể. Khi ấm, tập hợp bậc nào rốt cuộc cũng cho $3R$, nên nhiệt dung không phân biệt được chúng. Phải thử một mô hình ở nơi mà các đối thủ của nó nói khác đi, và ở đây, nơi ấy là vùng lạnh.
:::

Tác giả biết điều đó. Năm 1907, ông viết rằng giả thiết của mình là một giả thiết thô: các nguyên tử không độc lập với nhau, và trong tinh thể phải có cả những tần số khác [@einstein1907].

## Các nguyên tử cạnh nhau cùng dao động {#sec:qui-together}

Hãy xem lại bức tranh mà ta đã dùng. Một nguyên tử dao động, còn những nguyên tử bên cạnh đứng yên như những bức vách. Nhưng chúng cũng là nguyên tử. Chúng nhường chỗ, chúng đẩy những nguyên tử kế tiếp, và cứ thế dao động chạy khắp tinh thể.

Lấy một hàng mười quả cầu có lò xo ở giữa, và mỗi đầu là một bức vách (@fig:qui-together). Bây giờ cho tất cả các quả cầu đi sang phải một lúc, rồi tất cả sang trái. Lò xo giữa hai quả cầu hầu như không dãn, vì hai đầu của nó đi gần như cùng nhau. Vậy hầu như không có lực nào kéo các quả cầu về, và chuyển động chậm. Tiếp theo, cho mỗi quả cầu đi ngược với quả bên cạnh. Bây giờ mỗi lò xo bị ép hoặc bị kéo từ cả hai phía. Lực lớn, và chuyển động nhanh.

::: figure fig:qui-together {fig=p6-08-neighbours-shake-together width=1}
Một hàng mười quả cầu và mười một lò xo. Trên: tất cả các quả cầu đi cùng nhau, và các lò xo hầu như không thay đổi. Dưới: các quả cạnh nhau đi ngược nhau, và lò xo nào cũng bị kéo hoặc bị ép. Các mũi tên chỉ đoạn đi của mỗi quả cầu kể từ chỗ của nó.
:::

Một chuyển động trong đó mọi quả cầu đều đung đưa với cùng một tần số, ta gọi là một *nốt*. Dây đàn ghi ta cũng có những nốt như thế: một sóng dài, rồi hai nửa, rồi ba. Hàng mười quả cầu có mười nốt, không hơn. Mỗi nửa sóng cần ít nhất một quả cầu.

::: figure fig:qui-row {fig=p6-08-row-of-balls width=1 interactive=row-of-balls}
Bốn trong mười nốt của hàng. Để nhìn rõ đoạn đi của các quả cầu, ta vẽ nó lên trên và xuống dưới. Bên cạnh mỗi nốt có ghi tần số, lấy nốt chậm nhất làm đơn vị. Trong hình động, bạn chọn nốt.
:::

Nốt chậm nhất trong @fig:qui-row chỉ có tần số bằng một phần bảy nốt nhanh nhất. Mà hàng này còn ngắn. Trong một hàng một nghìn quả cầu, nốt chậm nhất chậm hơn nốt nhanh nhất 640 lần.

::: law law:qui-count-tones (Không dao động nào bị mất) {lean="none: đếm các toạ độ; một hệ n phương trình tuyến tính có n nghiệm"}
Tinh thể có $N$ nguyên tử thì có $3N$ nốt, đúng bằng số lò xo khi ta xét từng nguyên tử riêng. Các nốt không làm phiền nhau, chừng nào các dao động còn nhỏ. Mỗi nốt có tần số $\nu$ là một cái thang có bậc $h\nu$.
:::

Đó là phép đếm của @law:stp-count-motions. Với một tinh thể lớn, sáu chuyển động của cả khối không đáng kể. Vậy giới hạn nóng vẫn an toàn: $3N$ cái thang đều đang thức cho $3R$ với một mol nguyên tử, dù các bậc của chúng là bao nhiêu.

## Sóng dài thì rẻ {#sec:qui-long-waves}

Bây giờ vùng lạnh không còn là câu đố nữa. Bậc của một nốt là $h\nu$. Nốt chậm có bậc nhỏ. Khi $kT$ nhỏ, các nốt nhanh ngủ, nhưng những nốt chậm nhất vẫn còn thức.

::: figure fig:qui-long-waves {fig=p6-08-long-waves-are-cheap width=1}
Trái: một bậc cho mọi nguyên tử, cao hơn $kT$. Phải: cái thang của sáu nốt trong một tinh thể, từ chậm đến nhanh. Những nốt chậm có nhiều bậc nằm dưới $kT$.
:::

Bạn nghe được những nốt như thế. Âm thanh là một sóng dài trong tinh thể, có bước sóng hàng xentimét hay hàng mét. Quả chuông ngân lên bằng một trong những nốt chậm nhất của khối đồng thanh, và nốt ấy rẻ đến mức gõ nhẹ một cái là đủ.

Vậy tinh thể ở 10 K không chết. Nó giống một dàn nhạc mà các nhạc cụ giọng cao đã ngừng. Các nhạc cụ giọng trầm vẫn chơi tiếp.

Bạn đã biết phép đếm phải kết thúc ra sao. Tập P3 cho thấy nhiệt dung của tinh thể lạnh đi theo luỹ thừa bậc ba của nhiệt độ, với benzoic acid (axit benzoic) và với đồng (@sec:low-third-power). Ở đó, nó là một quy tắc rút ra từ các phép đo. @fig:qui-recall vẽ lại đường của đồng. Nếu bạn vẽ $C_p/T$ theo $T^2$, luỹ thừa bậc ba cho một đường thẳng, còn các electron cho độ cao nơi đường ấy bắt đầu. Mục sau sẽ tìm ra số 3 bằng một phép đếm.

::: figure fig:qui-recall {fig=p6-08-recall-t-cubed width=1}
Đồng từ 1 đến 5 K [@nsrds1968], vẽ như trong Tập P3. Độ dốc thuộc về các nguyên tử, còn độ cao ở 0 K thuộc về các electron.
:::

::: check chk:qui-which-wave
@fig:qui-check-wave có bốn nốt của hàng mười quả cầu. *(a)* Hãy xếp chúng theo năng lượng của bậc đầu tiên, rẻ nhất đứng trước. *(b)* Nốt chậm nhất có bậc 40 K, và tinh thể ở 100 K. Một nốt thức được một nửa khi $T$ bằng một phần ba bậc của nó. Những nốt nào trong bốn nốt đã thức quá một nửa?
:::

::: figure fig:qui-check-wave {fig=p6-08-check-which-wave width=1}
Bốn nốt của mười quả cầu, không theo thứ tự nào. Số nửa sóng cho bạn biết đó là nốt nào.
:::
