---
title: Đường thẳng hay đường cong
source: content/F5-programming-and-data-for-chemists/05-fitting/01-line-or-curve.md
source_hash: 7283ce08
translator: agent:vi-2026-12
reviewed_by: ""
---

Đường thẳng thật dễ chịu. Bạn vẽ được nó bằng thước, và một công thức cho ngay đường tốt nhất chỉ trong một lần tính (@der:fit-line). Vì thế các nhà hoá học lúc nào cũng tìm cách biến đường cong thành đường thẳng. Với một phân rã, cách ấy là logarit: từ $c = c_0\,\mathrm{e}^{-kt}$ ta có $\ln c = \ln c_0 - kt$, và độ dốc là $-k$. Vậy thì còn mất công khớp đường cong để làm gì?

## Logarit làm gì với sai số {#sec:cur-equal-errors}

Lấy lại phẩm màu ở đầu chương, với $c_0 = 1$ và $k = 1$ mỗi phút. Giả sử mỗi số đo sai 0,02, lên hoặc xuống. Lúc đầu, đó là 2 phần trăm của tín hiệu. Sau ba phút, bản thân tín hiệu chỉ còn 0,050, và cũng 0,02 ấy bây giờ là 40 phần trăm.

Bây giờ hãy lấy logarit, cho cả đầu trên và đầu dưới của sai số.

| $t$ tính bằng phút | tín hiệu | $\ln$ của tín hiệu | khi số đo cao hơn 0,02 | khi số đo thấp hơn 0,02 |
| --: | --: | --: | --: | --: |
| 0 | 1,000 | 0 | +0,02 | −0,02 |
| 1 | 0,368 | −1 | +0,05 | −0,06 |
| 2 | 0,135 | −2 | +0,14 | −0,16 |
| 3 | 0,050 | −3 | +0,34 | −0,51 |

Ở hàng nào sai số của số đo cũng như nhau. Trên tờ giấy có logarit, điểm cuối nhảy xa gấp khoảng hai mươi lần điểm đầu. Nó còn nhảy xuống xa hơn nhảy lên. Và nó nằm ở cuối đường thẳng, nơi một điểm có cánh tay đòn dài nhất.

::: figure fig:cur-line-of-logarithms {fig=f5-05-line-of-logarithms width=1}
Cùng bốn sai số trên hai loại giấy. Bên trái chúng bằng nhau. Bên phải chúng lớn dần, và thanh cuối cùng dài về phía dưới hơn phía trên. Tính bằng máy.
:::

Đường thẳng tốt nhất làm gì với những điểm như vậy? Nó coi mọi điểm như nhau. Những điểm chao đảo ở cuối được nó coi trọng ngang với những điểm yên ổn ở đầu. Cái giá phải trả là bao nhiêu thì có thể thử. Một máy tính tạo ra 4000 lần đo mô phỏng, mỗi lần có 21 số đo từ 0 đến 4 phút, mỗi số đo có sai số ngẫu nhiên 0,02. Phép khớp đường cong cho trung bình $k = 1{,}000$, và một lần đo riêng lẻ lệch khỏi đó 0,023. Đường thẳng qua các logarit cho 1,03, và một lần đo riêng lẻ lệch 0,107, gần gấp năm lần. Trong 40 phần trăm số lần đo còn có chuyện tệ hơn. Một số đo ở cuối tụt xuống dưới không, mà số âm thì không có logarit. Đành phải bỏ điểm ấy đi. Những điểm nào bị bỏ? Chỉ những điểm quá thấp, không bao giờ là điểm quá cao. Vì vậy các điểm còn lại nghiêng về một phía.

Đó là lời giải cho dự đoán ở trang đầu chương. Hai hằng số không bằng nhau, và khớp đường cong là cách tốt hơn. P4 Chương 3 cho thấy điều này với một phản ứng thật và bốn cách đi qua cùng một tờ số liệu (@ex:hon-four-ways). Ở đó cũng có cách cứu đường thẳng: cho mỗi logarit đúng trọng số của nó (@law:hon-weight-of-a-log).

Vậy khi nào đường thẳng qua các logarit là công bằng? Khi sai số lớn lên và nhỏ đi cùng với tín hiệu. Nếu mỗi số đo sai 2 phần trăm của *chính nó*, thì logarit nào cũng sai 0,02, và đường thẳng có lí do chính đáng để coi chúng như nhau. Nó còn có lợi cho mắt bạn, vì trên một đường thẳng, chỗ bị cong lộ ra sớm hơn nhiều so với trên đường cong. Và nó cho một số đoán đầu tiên rất tốt để khớp đường cong. Chúng ta sẽ trở lại chuyện đó ở @sec:cur-read-from-the-plot.

## Đường thẳng qua một thứ không thẳng {#sec:cur-line-through-a-curve}

Còn một loại rắc rối thứ hai, và nó không cần đến logarit. Người ta kẻ một đường thẳng qua đoạn đầu của đường cong, chẳng hạn để lấy tốc độ lúc bắt đầu phản ứng. Họ nói: ở đó nó vẫn gần như thẳng. Gần như thẳng là thẳng đến đâu?

::: example ex:cur-line-through-a-curve (Ba đường thẳng qua một đường cong)
Một phẩm màu phai theo $\mathrm{e}^{-t}$, và các số đo không có chút sai số nào. Chúng ta lấy 11 số đo cách đều nhau rồi đặt đường thẳng tốt nhất đi qua. Làm như vậy ba lần: đến 0,5 phút, đến 1 phút và đến 2 phút. Độ dốc thật lúc bắt đầu là −1. Với mỗi lần, chương trình `05-line` in ra phương trình của đường thẳng, $r^2$, rồi sau chữ `misses` (độ lệch) là khoảng cách mà điểm đầu, điểm giữa và điểm cuối nằm cao hơn đường thẳng.

```text
$ go run ./F5/cmd/05-line
to 0.5  line 0.985 -0.785 t  r2 0.995  misses +0.015 -0.010 +0.014
to 1.0  line 0.950 -0.625 t  r2 0.981  misses +0.050 -0.031 +0.043
to 2.0  line 0.859 -0.413 t  r2 0.930  misses +0.141 -0.078 +0.103
```

Hãy nhìn hàng thứ nhất. $r^2$ là 0,995, và nhiều người sẽ tự hào đem in con số này. Thế mà độ dốc là −0,785 chứ không phải −1. Nó sai 21 phần trăm, dù mọi số đo đều hoàn hảo. Ở hàng cuối, độ dốc sai 59 phần trăm mà $r^2$ vẫn là 0,93.
:::

::: figure fig:cur-line-through-a-curve {fig=f5-05-line-through-a-curve width=1}
Ở trên: một đường cong, ba độ dài của lần đo, ba đường thẳng. Ở dưới: phần còn lại giữa các điểm và từng đường thẳng. Lần nào hình vòng cung cũng có mặt. Tính bằng chương trình `05-line`.
:::

Ba độ lệch kể câu chuyện này hay hơn $r^2$. Cộng, trừ, cộng. Ở hai đầu, các điểm nằm trên đường thẳng, còn ở giữa thì nằm dưới. Nếu vẽ cả mười một điểm, bạn thấy một hình vòng cung. Ngẫu nhiên không làm ra vòng cung. Ngẫu nhiên làm ra một mớ dấu cộng và dấu trừ lộn xộn, còn vòng cung thì nói rằng mô hình sai hình dạng. Bạn đã gặp chuyện này ở F3 (@sec:fit-good-r-bad-line), và Frank Anscombe đã làm ra bốn bộ số nổi tiếng để cho mọi người thấy nó [@anscombe1973].

Vậy bạn có một quy tắc chỉ tốn một hình vẽ. *Hãy vẽ phần còn lại, và nhìn hình dạng của nó trước khi nhìn bất kì con số nào.* Lộn xộn là tốt. Vòng cung, hình sóng hay hình quạt là một lời nhắn.

::: figure fig:cur-check-line {fig=f5-05-check-line-fair width=1}
Dùng cho phần tự kiểm tra: phần còn lại trong ba phép khớp với đường thẳng. Các con số này được bịa ra.
:::

::: check chk:line-or-curve
1. @fig:cur-check-line cho thấy phần còn lại của ba phép khớp. Ở phép khớp nào thì đường thẳng là công bằng? Bạn nói gì về hai phép kia?
2. Một số đo là 0,10 ± 0,02. Logarit của nó có thể dịch lên bao xa, và xuống bao xa? ($\ln 1{,}2 = 0{,}18$, $\ln 0{,}8 = -0{,}22$.)
3. Một thiết bị đếm hạt, và mỗi số đo sai khoảng 3 phần trăm của chính nó. Ở đây đường thẳng qua các logarit có công bằng không?
4. Có người bỏ hết các số đo dưới không trước khi lấy logarit. Vì sao việc đó làm kết quả sai, chứ không chỉ kém chính xác?
:::

Đường cong không có công thức nào cho ngay $k$ tốt nhất trong một lần tính. Chương trình phải đi tìm. Làm sao nó biết phải đi hướng nào?
