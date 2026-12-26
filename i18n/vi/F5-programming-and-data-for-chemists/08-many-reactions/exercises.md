---
title: Bài tập
source: content/F5-programming-and-data-for-chemists/08-many-reactions/exercises.md
source_hash: 59df0d07
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn làm được cả 16 bài với bút chì và máy tính bỏ túi, không bài nào cần mở máy tính. Bài nào cho sẵn kết quả in ra thì kết quả ấy lấy từ các chương trình của chương này. Các danh sách và hằng số của chúng là bịa ra cho những bài này, trừ khi bài nói rõ là không khí.

## Những bước đầu tiên

::: exercise exr:mny-four-steps {level=1 kind=computation}
@fig:mny-problem-four có bốn giai đoạn và một bảng trống. Các hằng số là 2; 0,5; 0,3 và 5, từ trên xuống dưới. Lượt chạy bắt đầu với 1 A, 1 B, và không có gì khác.

::: figure fig:mny-problem-four {fig=f5-08-problem-four-steps width=1}
Bốn dòng và bảng của chúng, để bạn điền.
:::

(a) Hãy điền bảng.

(b) Lúc đầu mỗi tốc độ lớn bao nhiêu? Năm độ dốc lớn bao nhiêu?

(c) Sau 1 s có 0,4405 A; 0,3828 B; 0,4522 C; 0,0495 D và 0,0577 E. Hãy tính bốn tốc độ và năm độ dốc.

(d) Trong một C, một D và một E có giấu bao nhiêu A và bao nhiêu B? Dùng điều đó để viết hai tổng phải giữ nguyên. Kiểm thử cả hai với các số của câu (c).
:::

::: exercise exr:mny-longest {level=1 kind=computation}
Ba sự phân huỷ có các hằng số 5; 0,2 và 3000 mỗi giây.

(a) Với mỗi sự phân huỷ, bước Euler an toàn dài nhất là bao nhiêu?

(b) Cả ba cùng chạy trong một cái cốc, và bạn muốn theo dõi chúng 10 phút. Bạn cần ít nhất bao nhiêu bước?

(c) Phần nhanh nhất xong sau 10 ms. Lúc ấy nó còn lại bao nhiêu? Vì sao sau chín phút nó vẫn cai quản bước đi?
:::

::: exercise exr:mny-ringing {level=1 kind=computation}
Hãy nhìn hình bên trái của @fig:mny-jump-over. Trong một lượt chạy với bước 0,020 s, một cú đẩy bằng 8 biến thành −4,8, rồi 2,88, rồi −1,728.

(a) Mỗi bước nhân cú đẩy với số nào?

(b) Tốc độ tắt $\lambda$ là bao nhiêu? Bước an toàn dài nhất là bao nhiêu?

(c) Với bước 0,030 s thì cú đẩy bằng 8 sẽ thành gì? Hãy viết hai giá trị đầu.

(d) Một bước 0,020 s *nhìn từ điểm cuối* để lại bao nhiêu của cú đẩy?
:::

::: exercise exr:mny-which-sum {level=1 kind=context views=true}
Một phân tử lớn E giúp một phân tử nhỏ S trở thành P. Nó nhận S vào, giữ lấy, rồi lại thả ra, còn nguyên hoặc đã biến đổi:

```text
E + S -> ES
ES -> E + S
ES -> E + P
```

(a) Bạn thấy gì trong ống nghiệm, nếu S không màu và P màu vàng? Hãy vẽ ống nghiệm lúc đầu và lúc cuối.

(b) Một cái hộp nhỏ lúc đầu có 3 E và 8 S. Một lát sau có 2 ES và 4 S. Trong hộp có bao nhiêu E và bao nhiêu P? Hãy vẽ cái hộp.

(c) Hãy viết bảng của ba giai đoạn. Tìm hai tổng phải giữ nguyên. Kiểm thử cả hai với cái hộp của bạn.

(d) Với chính cái hộp ấy, một chương trình in ra E = 1, S = 4, ES = 2 và P = 3. Tổng nào trong hai tổng cho bạn biết là có gì đó sai?
:::

## Thêm một ý nữa

::: exercise exr:mny-one-end-step {level=2 kind=derivation}
A thành B với hằng số $k$. Có $a$ của A và $b$ của B, và ta đi một bước dài $h$ nhìn từ điểm cuối.

(a) Hãy tìm cả hai lượng sau bước ấy. Hãy chứng tỏ tổng của chúng giữ nguyên.

(b) Lấy $k$ = 0,5 mỗi phút, $h$ = 4 min, $a = 1$ và $b = 0$. Bạn được gì? Giá trị đúng của A là 0,135.

(c) Hãy đi hai bước, mỗi bước 2 min. Rồi đi thêm đúng chừng ấy, như trong @fig:mny-halves. Trong ba con số của bạn, số nào tốt nhất?
:::

::: exercise exr:mny-how-long {level=2 kind=estimation}
Một máy tính đi được một triệu bước của một mạng nhỏ trong một giây.

(a) Bạn theo dõi một ngày bằng những bước dài $10^{-4}$ s. Máy phải làm việc bao lâu?

(b) Với danh sách của không khí, bước Euler an toàn dài nhất là khoảng $3 \times 10^{-9}$ s. Bây giờ máy phải làm việc bao lâu?

(c) Chương trình nhìn từ điểm cuối của ta đã thử 11 656 bước. Mỗi bước tốn hơn nhiều: nó có ba phần, mỗi phần khoảng bốn số đoán, và mỗi số đoán cần một bảng 23 nhân 23. Cứ cho là một bước như thế tốn bằng 10 000 bước đơn giản. Bên nào thắng, và thắng bao nhiêu?
:::

::: exercise exr:mny-two-alike {level=2 kind=derivation}
Trong giai đoạn `2 A -> B`, cho độ dốc của A là $-ka^2$. Một bước nhìn từ điểm cuối bắt đầu ở $a = 1$ và đáp xuống $x$.

(a) Hãy viết phương trình cho $x$. Giải nó với $kh = 2$ bằng công thức nghiệm của phương trình bậc hai. Có hai nghiệm. Bạn chọn nghiệm nào, và vì sao?

(b) Hãy tìm lại đáp án ấy bằng cách đoán, như trong @fig:mny-guess. Bắt đầu với $x = 1$ và tìm ba số đoán tốt hơn.

(c) Giá trị đúng là $1/(1 + kh)$. Hãy so với $kh = 2$ và với $kh = 200$. Trong trường hợp thứ hai, một bước Euler sẽ cho gì?
:::

::: exercise exr:mny-lost-atom {level=2 kind=data}
Một người bạn viết danh sách của sự phân huỷ chậm của $\ce{N2O5}$ (@mech:fas-n2o5) vào một tệp. Bạn ấy bắt đầu với 1 mol chất này trong một lít. Không có thông báo nào hiện ra, và mọi đường cong đều trơn. Bạn cộng các nguyên tử nitrogen lại ở từng thời điểm, và được @fig:mny-problem-lost.

```text
N2O5 -> NO2 + NO3 ; 0.044
NO2 + NO3 -> N2O5 ; 7.5e8
NO2 + NO3 -> NO + NO2 + O2 ; 2.9e5
NO + NO3 -> NO2 ; 1.6e10
```

::: figure fig:mny-problem-lost {fig=f5-08-problem-lost-atom width=1}
Những gì chương trình cho, và tổng số nguyên tử nitrogen trong tất cả các chất.
:::

(a) Lúc đầu có bao nhiêu nitrogen, và lúc cuối có bao nhiêu? Đáng lẽ phải là bao nhiêu?

(b) Hãy đếm nguyên tử của từng giai đoạn. Dòng nào sai? Bạn sửa nó thế nào?

(c) Hãy giải thích giá trị cuối. Từ hai $\ce{N2O5}$ thì ra bao nhiêu $\ce{NO2}$ trong danh sách sai, và bao nhiêu trong danh sách đúng?

(d) Vì sao tổng giảm từ từ chứ không giảm ngay lập tức?
:::

::: exercise exr:mny-two-tolerances {level=2 kind=context}
Hãy dùng bảng của @sec:mny-not-promised.

(a) Bạn cần một hình vẽ của A từ 0 đến 40 s, cao 5 cm. Với dung sai $10^{-2}$, sai số của A ở 40 s là 0,0006. Trên giấy, đó là một khoảng bao xa? Như thế có đủ tốt không?

(b) Bạn muốn tìm một hằng số từ phần đuôi của đường cong, và muốn thế thì A ở 400 000 s phải đúng đến 0,1 %. Bạn chọn dung sai nào?

(c) Khi dung sai nhỏ đi mười lần thì số bước tăng bao nhiêu lần? Hãy nêu lí do của con số ấy, dựa vào dòng 4 của @alg:mny-step-control.

(d) Với $10^{-6}$ thì theo bạn phải có bao nhiêu bước?
:::

::: exercise exr:mny-steady {level=2 kind=derivation views=true}
B của @sec:mny-three-lines sinh ra chậm và bị lấy đi nhanh. Sau những giây phút đầu tiên, độ dốc của nó rất nhỏ so với những gì chảy vào và chảy ra (@law:nev-steady-state-fair). Vậy hãy đặt độ dốc của B bằng 0.

(a) Hãy chứng tỏ $3 \times 10^7\, b^2 + 10^4\, b\, c = 0{,}04\, a$.

(b) Ở 40 s, $a = 0{,}7158$ và $c = 0{,}2842$. Hãy tìm $b$, rồi so nó với 9,186 × 10⁻⁶, số mà chương trình tốt cho ra.

(c) Ngay sau những giây phút đầu tiên, khi $a = 1$ và $c = 0$, $b$ lớn bao nhiêu?

(d) Hãy vẽ cái cốc ở 40 s, và bên cạnh nó tả bằng lời một cái hộp có 100 000 hạt: bao nhiêu hạt là A, bao nhiêu là B, bao nhiêu là C? Bạn có vẽ được cái hộp này không?

(e) Người bạn ở trang đầu muốn bỏ B ra. Bây giờ bạn nói gì với bạn ấy? Nhờ phương trình này, bạn ấy có thể bớt được những bước nào của lượt chạy, và mất khoảnh khắc nào?
:::

## Xa hơn một bước

::: exercise exr:mny-three-tanks {level=3 kind=computation}
Ba giai đoạn đứng thành một hàng: `A -> B ; 0.5`, `B -> C ; 2` và `C -> D ; 0.1`. Các hằng số tính mỗi phút. Lúc đầu có 1 A.

(a) Hãy viết các phương trình cho một bước nhìn từ điểm cuối, với $h$ = 1 min. Bạn giải chúng theo thứ tự nào thì không cần đoán gì cả?

(b) Hãy đi hai bước như thế. Kiểm thử tổng.

(c) Hãy đi bốn bước Euler với $h$ = 1 min. Bạn nhận thấy điều gì? @eq:mny-longest nói gì?

(d) Các giá trị đúng ở 2 min là 0,368; 0,117; 0,471 và 0,045. Với bốn bước 0,5 min nhìn từ điểm cuối, bạn sẽ được 0,410; 0,116; 0,422 và 0,053. Hãy so với câu (b). Bước còn một nửa thì sai số của A ra sao?
:::

::: exercise exr:mny-swing {level=3 kind=context}
Đây là một danh sách bịa ra và biết dao động. X làm ra thêm chính nó, Y ăn X rồi nhiều lên nhờ thế, và Y tàn dần. (Chất làm ra thêm chính nó có một chương riêng: @sec:osc-one-makes-two.)

```text
X -> 2 X ; 1
X + Y -> 2 Y ; 1
Y -> Z ; 1
```

(a) Hãy viết độ dốc của X và của Y. Với những lượng nào thì cả hai đứng yên?

(b) Bắt đầu với X = 1 và Y = 0,5. Hãy đi ba bước Euler với $h$ = 0,5.

(c) Một chương trình đã đi tiếp. Sau 4 đơn vị thời gian, Euler có X = −0,02. Nhìn từ điểm cuối, với chính bước ấy, X và Y ở trong khoảng từ 0,5 đến 1,5 và tiến ngày càng gần đến 1 và 1. Đường cong đúng không làm như cả hai. Nó chạy vòng quanh mãi trên một đường khép kín. Mỗi phương pháp làm gì với một dao động?

(d) Với đường cong đúng, số $V = X - \ln X + Y - \ln Y$ không bao giờ thay đổi. Hãy tính nó cho lúc đầu. Sau 3,5 đơn vị thời gian, Euler có X = 0,293 và Y = 3,133. Sau 4 đơn vị thời gian, phương pháp kia có X = 0,841 và Y = 1,156. Với hai trường hợp ấy, $V$ là bao nhiêu?

(e) Có người cho bạn xem một lượt chạy trong đó dao động tắt dần. Làm sao bạn biết được đó là do phản ứng hay do chương trình?
:::

::: exercise exr:mny-one-and-two {level=3 kind=derivation}
Vì sao chương trình được phép "đi thêm đúng chừng ấy"? Hãy lấy một sự phân huỷ với $z = kh$, và một bước nhìn từ điểm cuối.

(a) Với $z$ nhỏ, ta có $\frac{1}{1 + z} = 1 - z + z^2 - \dots$ và $\mathrm{e}^{-z} = 1 - z + \frac{z^2}{2} - \dots$ Sai số của một bước lớn bao nhiêu?

(b) Hãy làm như thế với hai nửa bước, dùng bình phương của $\frac{1}{1 + z/2}$.

(c) Vậy vì sao hai lần số thứ hai trừ đi số thứ nhất là một đáp án tốt hơn? Sai số của nó nhiều nhất là cỡ luỹ thừa nào của $z$?

(d) Hãy kiểm thử với $z = 0{,}1$. Tính cả ba sai số.

(e) Chương trình nhận đáp án tốt hơn, nhưng lại đo sai số của đáp án kém hơn. Như thế có trung thực không?
:::

::: exercise exr:mny-which-constant {level=3 kind=data}
Bạn có tiền để đo lại *một* hằng số tốc độ của không khí sạch. Bạn muốn biết HO lúc giữa trưa cho chính xác hơn. Cột số thứ nhất cho biết HO thay đổi ra sao khi hằng số lớn thêm 10 phần trăm, theo chương trình của ta. Cột thứ hai là số lần mà hằng số có thể sai, về phía lớn hơn hay nhỏ hơn, theo hai bản đánh giá.

| Giai đoạn | HO lúc giữa trưa, khi thêm 10 % | Hằng số có thể sai bao nhiêu lần |
| :-- | --: | --: |
| 6: `O* + N2` | −3,6 % | 1,26 |
| 8: `O* + H2O` | +5,3 % | 1,26 |
| 11: `HO + CO` | −3,5 % | 1,12 |
| 12: `HO + CH4` | −3,7 % | 1,20 |
| 19: `HO2 + NO` | +1,2 % | 1,26 |
| 23: `HO2 + CH3O2` | −0,4 % | 2,0 |
| 24: `HO + NO2` | −2,0 % | 2,0 |

(a) Ở cột thứ nhất, giai đoạn nào làm HO thay đổi nhiều nhất? Hằng số nào được biết kém nhất?

(b) Hãy lấy từng hằng số ở mức cao nhất của nó, và ước lượng HO thay đổi bao nhiêu. Trước hết hãy coi như một đường thẳng: phần trăm gấp đôi thì tác động gấp đôi.

(c) Bạn sẽ đo lại hằng số nào?

(d) Với số lần là 2 thì đường thẳng quá đơn giản. Với $\text{HO} \sim k^{s}$, hãy tìm $s$ cho giai đoạn 24 từ cột thứ nhất, rồi ước lượng lại.

(e) Giai đoạn 1, ánh sáng chiếu vào ozone, làm HO thay đổi 5,7 %, và nó không có trong bảng. Vì sao? Bạn sẽ làm gì về chuyện này?
:::

::: exercise exr:mny-seven-digits {level=3 kind=computation}
Một con chip nhỏ giữ các số với 7 chữ số, còn một máy tính giữ 16. Cả hai theo dõi A → B với 0,04 mỗi giây trong 40 s, bằng các bước Euler từ A = 1. Giữa 0,5 và 1, các số có 7 chữ số đứng cách nhau $6 \times 10^{-8}$, và các số có 16 chữ số cách nhau $1{,}1 \times 10^{-16}$.

(a) Khi có một triệu bước, bước đầu tiên làm A thay đổi bao nhiêu? Trên thang 7 chữ số, đó là bao nhiêu nấc?

(b) Còn với một trăm triệu bước? Con chip làm gì với kết quả?

(c) Với bao nhiêu bước thì máy tính 16 chữ số gặp chính rắc rối ấy? Mỗi giây một triệu bước thì mất bao lâu?

(d) Ở đây sai số của Euler là khoảng $0{,}26/n$ với $n$ bước. Ở một triệu bước, việc làm tròn cho sai số $5{,}6 \times 10^{-5}$, và nó tăng theo $n$. Vậy số bước tốt nhất cho con chip vào khoảng bao nhiêu?
:::

::: exercise exr:mny-file-for-a-friend {level=3 kind=context}
Một người bạn gửi cho bạn tệp này. Bạn ấy viết: "Nó chạy đấy, và các đường cong trông trơn lắm."

```text
O3 -> O2 + O ; 3e-4
O + O2 -> O3 ; 1.5e-14
NO + O3 -> NO2 ; 1.8e-14
```

(a) Có một giai đoạn không cân bằng. Giai đoạn nào? Thiếu gì?

(b) Chương trình chỉ cần những gì đang có. Còn *bạn* thì cần bốn điều nào trước khi tin được dù chỉ một con số?

(c) Trong danh sách của @sec:mny-air-list, giai đoạn thứ hai có thêm một chất nữa ở cả hai vế. Điều đó làm đơn vị của hằng số thay đổi thế nào? Bạn sẽ hỏi bạn mình điều gì về con số của bạn ấy?

(d) Hãy viết một tệp tốt hơn: có chú thích ở đầu, và một chú thích cho mỗi dòng.

(e) Hãy viết hai bài kiểm thử mà một người thứ ba làm được với tệp của bạn mà không phải hỏi bạn.
:::
