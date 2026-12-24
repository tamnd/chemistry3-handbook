---
title: Bài tập
source: content/P4-chemical-kinetics/02-the-shape-of-a-fading-line/exercises.md
source_hash: 1a8f83be
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả một buổi tối, và bài nào trong số đó cũng có gợi ý trong phần lời giải. Hãy đoán đáp án trước khi tính, và viết điều bạn đoán ra. Những con số không ghi nguồn là tự đặt ra.

## Những bước đầu tiên

::: exercise exr:fad-two-halves {level=1 kind=computation}
Ba chất mất dần. Đây là hai chu kì bán huỷ đầu tiên của chúng. Bậc của mỗi chất là bao nhiêu? Chất nào đi đến chỗ hết sạch?

- *(a)* 12,0 phút và 24,0 phút.
- *(b)* 30,0 s và 21,2 s.
- *(c)* 5,0 h và 5,1 h, mỗi số đúng đến 3 phần trăm.
:::

::: exercise exr:fad-read-the-unit {level=1 kind=derivation}
Một bảng có bốn hằng số này, và có người quên ghi các phương trình tốc độ: $\qty{3.1e-4}{1/s}$; 0,52 L/(mol s); 0,20 $\mathrm{L^{1/2}\,mol^{-1/2}\,s^{-1}}$; $\qty{4.0e-6}{mol/(L s)}$. Hãy cho biết bậc của từng phản ứng. Sau đó, chỉ từ các đơn vị, hãy chứng tỏ rằng $k\,c_0^{n-1}\,t_{1/2}$ không có đơn vị với mọi $n$.
:::

::: exercise exr:fad-down-to-one-percent {level=1 kind=computation}
Ba chất có chu kì bán huỷ 10 phút từ cùng một lượng lúc đầu, với các bậc 0, 1 và 2. Khi nào thì mỗi chất còn một phần trăm? Trước hết hãy đoán số nào lớn hơn: tỉ số của hai thời gian sau, hay tỉ số của hai thời gian đầu.
:::

::: exercise exr:fad-excess-of-eight {level=1 kind=estimation}
A có 0,0025 mol/L và B có 0,020 mol/L. Bạn đọc $k'$ từ đường thẳng của $\ln[\ce{A}]$, trong 75 phần trăm đầu tiên, rồi chia nó cho $[\ce{B}]_0$. $k$ của bạn sai bao nhiêu, và lệch về phía nào? Các số đọc của bạn đúng đến 2 phần trăm. Dư như vậy đã đủ chưa? Một dòng tính toán thay đổi được gì?
:::

::: exercise exr:fad-half-empty-tank {level=1 kind=context}
Một cái bể cao có lỗ ở đáy cạn hết trong 24 phút. Khi nào còn một nửa độ cao? Khi nào còn một phần tư? Có người đọc được "một nửa" sau 7 phút và nói: "Vậy nó sẽ cạn sau 14 phút." Người này đã tin điều gì về bậc?
:::

## Hai ý cùng một lúc

::: exercise exr:fad-three-halves {level=2 kind=data views=true}
Trong một lần chạy, còn lại chừng này.

| Thời gian, phút | 0 | 5 | 10 | 15 | 20 | 30 | 40 | 50 | 60 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $c$, mol/L | 0,1000 | 0,0686 | 0,0500 | 0,0380 | 0,0299 | 0,0199 | 0,0142 | 0,0106 | 0,0082 |

Đọc hai chu kì bán huỷ từ bảng và tìm bậc. Sau đó đổi cách nhìn: vẽ $c$ và luỹ thừa của $c$ mà bậc của bạn đòi hỏi, đồ thị này ở dưới đồ thị kia. Đồ thị thứ hai có thẳng không? Tìm $k$ cùng với đơn vị của nó. Cuối cùng, hãy nói trong một câu chu kì bán huỷ thứ ba sẽ là bao nhiêu, và thử điều đó trên bảng.
:::

::: exercise exr:fad-full-enzyme {level=2 kind=context}
Một enzyme bận rộn phân huỷ một chất với $r_\mathrm{max}$ = 4 đơn vị mỗi giờ và $K_\mathrm{M}$ = 4 đơn vị. (Các đơn vị tự đặt ra, và không có chất nào như thế.) Mất bao lâu để chất ấy giảm một nửa từ 40 đơn vị, từ 20 và từ 2? Ở mỗi lúc bắt đầu, bậc là bao nhiêu? Có người chỉ biết con số cho 2 đơn vị và gọi nó là "chu kì bán huỷ". Điều gì sẽ sai khi lượng lúc đầu là 40? Hãy dùng @fig:fad-problem-high-start.
:::

::: figure fig:fad-problem-high-start {fig=p4-02-problem-high-start width=0.9}
Cho @exr:fad-full-enzyme. Chất ấy với cùng một enzyme, từ ba lượng lúc đầu.
:::

::: exercise exr:fad-a-foot {level=2 kind=computation}
Ít A và nhiều B cho các hằng số này: 0,0042; 0,0074 và 0,0138 1/s ở 0,050; 0,100 và 0,200 mol/L của B. Hãy tìm xem A làm gì khi không có B, và tìm hằng số thật của con đường có B. Ở 0,050 mol/L của B, bao nhiêu phần của A đi theo mỗi con đường? Có người chỉ đo ở 0,100 mol/L rồi chia. Người ấy sai bao nhiêu?
:::

::: exercise exr:fad-went-home-early {level=2 kind=context}
Một báo cáo viết: "Lần chạy được theo dõi đến 40 phần trăm. Đồ thị của $\ln c$ thẳng, nên bậc là một. Các số đọc đúng đến 2 phần trăm." Hãy dùng bảng của @ex:fad-how-far và @fig:fad-how-far-to-follow. Báo cáo này không loại được những bậc nào? Các tác giả vẫn còn cái bình, nhưng chỉ còn thời gian cho hai chu kì bán huỷ là nhiều nhất. Bạn sẽ bảo họ đọc gì?
:::

::: exercise exr:fad-one-and-a-half {level=2 kind=computation}
A với 0,020 và B với 0,030 mol/L phản ứng một đổi một, với $k$ = 0,50 L/(mol s). Khi nào một nửa A đã hết? Khi nào 90 phần trăm đã hết? Với mỗi trường hợp, hãy so với thời gian mà một lượng dư thật sự, $k' = k[\ce{B}]_0$, sẽ cần. Vì sao trường hợp thứ hai tệ hơn nhiều đến thế?
:::

::: exercise exr:fad-four-mixtures {level=2 kind=data}
Bốn hỗn hợp, bốn tốc độ đầu.

| Hỗn hợp | $[\ce{A}]$, mol/L | $[\ce{B}]$, mol/L | $r_0$, mol/(L s) |
| --- | --- | --- | --- |
| 1 | 0,010 | 0,010 | $\qty{2.0e-4}{}$ |
| 2 | 0,020 | 0,010 | $\qty{4.1e-4}{}$ |
| 3 | 0,010 | 0,040 | $\qty{3.9e-4}{}$ |
| 4 | 0,020 | 0,040 | $\qty{8.1e-4}{}$ |

Tìm cả hai bậc, tìm $k$ và đơn vị của nó. Mỗi tốc độ đúng đến 5 phần trăm. Mỗi bậc chắc chắn đến đâu? Vì sao người ta chọn 0,040 cho B mà không chọn 0,020? Phương trình là $\ce{A + B -> P}$. Điều này nói gì về con đường mà các phân tử đi?
:::

::: exercise exr:fad-water-clock {level=2 kind=derivation}
Một cái bể có thành thẳng và có lỗ, cao 20 cm, cạn hết trong 20 phút. Hãy tính độ cao cứ 2 phút một lần. Các vạch ở phía trên cách nhau bao xa, và ở phía dưới bao xa? Ngày xưa người ta từng làm những cái bình trong đó mức nước hạ cùng một khoảng trong mỗi phút. Cho bình có bán kính $R$ ở độ cao $h$. Hãy chứng tỏ rằng $R$ phải tăng như $h^{1/4}$. Hãy vẽ cái bình ấy.
:::

## Cho một buổi tối dài

::: exercise exr:fad-quarters-and-tenths {level=3 kind=derivation views=true}
Bạn không bắt buộc phải dùng các nửa. Gọi $t_1$ là thời gian từ 1 đến phần $f$, và $t_2$ là thời gian từ $f$ đến $f^2$. Hãy chứng tỏ rằng $t_2/t_1 = f^{1-n}$. Thử điều đó với $f = \tfrac{1}{2}$. Sau đó vẽ tỉ số theo bậc cho $f = \tfrac{3}{4}$, $\tfrac{1}{2}$ và $\tfrac{1}{10}$ trong cùng một đồ thị. Mỗi thời gian đúng đến 3 phần trăm. $f$ nào cho bậc tốt nhất? Bạn sẽ dùng $f$ nào, nếu không thể đọc tín hiệu của bạn khi nó ở dưới 10 phần trăm?
:::

::: exercise exr:fad-order-that-moves {level=3 kind=data}
Một chất khí vỡ ra trên một kim loại nóng. Người ta đo tốc độ của nó ở sáu áp suất.

| Áp suất, kPa | 20 | 10 | 5 | 2,5 | 1,25 | 0,625 |
| --- | --- | --- | --- | --- | --- | --- |
| Tốc độ, kPa/min | 5,00 | 4,29 | 3,33 | 2,31 | 1,43 | 0,81 |

Tìm bậc giữa mỗi hai điểm cạnh nhau. Bậc thay đổi thế nào? Một người bạn của bạn lấy sáu điểm, kẻ một đường thẳng qua các logarit của chúng, và báo cáo "bậc 0,53". Hãy nói điều này sai ở đâu. Tìm một định luật có hai hằng số khớp với số liệu, và tìm hai hằng số ấy. (@fig:fad-problem-order-that-moves giúp bạn. Một chia cho tốc độ theo một chia cho áp suất là một cách nhìn tốt.)
:::

::: figure fig:fad-problem-order-that-moves {fig=p4-02-problem-order-that-moves width=0.8}
Cho @exr:fad-order-that-moves. Sáu tốc độ trên hai trục logarit, và đường thẳng duy nhất của người bạn.
:::

::: exercise exr:fad-next-cold-run {level=3 kind=context}
Ở 6 °C, thuốc nhuộm trong @sec:fad-dye chỉ có hai hằng số: 0,147 mỗi phút ở 0,016 mol/L hydroxide và 0,189 ở 0,024 [@salahudeen2020]. Hãy kẻ một đường thẳng và một luỹ thừa qua hai điểm. Tính xem mỗi định luật nói gì ở 0,002; 0,004; 0,008; 0,048 và 0,08 mol/L. Bạn được xin thêm hai lần chạy. Một lần chạy đúng đến 2 phần trăm, cứ 30 giây có một số đọc, và bạn muốn có ít nhất năm số đọc trong chu kì bán huỷ đầu tiên. Lượng dư phải đủ lớn để sai số dưới 1 phần trăm. Bạn chọn hai lần nào, và bạn sẽ nói gì với từng kết quả có thể xảy ra?
:::
