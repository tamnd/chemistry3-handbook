---
title: Đi xuống từng bước
source: content/T2-transport-phenomena-and-unit-operations/09-distillation/03-stepping-down.md
source_hash: 2d627b86
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái khung có một đường cong và hai đường thẳng, mà vẫn chưa có mâm nào. Bây giờ hãy đi xuống dọc theo tháp. Bạn cần bao nhiêu tầng để đi từ 95 phần trăm xuống 5?

## Một góc, một bậc {#sec:dst-corner}

Hãy bắt đầu ở đỉnh, tại điểm $(x_\mathrm{D}, x_\mathrm{D})$. Hơi ra khỏi bậc thứ nhất thành sản phẩm, nên $y_1 = x_\mathrm{D}$. Chất lỏng nào đồng ý với hơi này? Đi *ngang* đến đường cong và đọc $x_1$. Hơi nào đi qua chất lỏng này, ở giữa tầng 1 và tầng 2? Đi *xuống* đến đường thẳng và đọc $y_2$. Rồi lại ngang, rồi lại xuống.

::: figure fig:dst-one-corner-one-tray {fig=t2-09-one-corner-one-tray width=1}
Bên trái là bốn tầng của tháp, bên phải là chính bốn tầng ấy trên giản đồ. Mỗi góc trên đường cong là một tầng: chất lỏng và hơi đi ra khỏi nó. Mỗi góc trên đường thẳng là một khoảng giữa hai tầng: chất lỏng và hơi đi qua nhau ở đó.
:::

Hãy đặt ngón tay lên một góc trong @fig:dst-one-corner-one-tray và nói nó là gì. Toàn bộ nghệ thuật là ở đó.

- *Góc trên đường cong* là một bậc. Nó cho bạn $x_n$ và $y_n$, hai thứ ra khỏi cùng một tầng và đồng ý với nhau.
- *Góc trên đường thẳng* là một khoảng giữa hai tầng. Nó cho bạn $x_n$ và $y_{n+1}$, hai thứ đi qua nhau và tuân theo phép cân bằng.
- *Đoạn nằm ngang* nói trên tầng này chất lỏng nghèo A đi bao nhiêu.
- *Đoạn thẳng đứng* nói hơi của tầng kế tiếp nghèo A hơn bao nhiêu.

Vậy hãy đếm các góc trên *đường cong*. Ngoài ra không có gì là một bậc.

## Khi nào thì đổi đường? {#sec:dst-change-line}

Lúc đầu bạn bước giữa đường cong và đường trên. Ở dưới chỗ vào của nguyên liệu thì phải dùng đường dưới. Vậy bạn đổi đường ở bậc tiếp liệu. Nhưng ai chọn bậc tiếp liệu? Chính bạn. Bạn tìm tầng nào hợp với nguyên liệu nhất.

*Quy tắc:* ở mỗi bước, hãy lấy đường thẳng nào xa đường cong hơn. Chừng nào bạn còn ở bên phải chỗ gặp nhau, đó là đường trên. Góc đầu tiên trên đường cong nằm ở bên trái chỗ ấy là bậc tiếp liệu. Từ đó bạn bước xuống đường dưới.

::: figure fig:dst-steps-frame-by-frame {fig=t2-09-steps-frame-by-frame width=1}
Sáu hình của một bản vẽ: cái khung, bước đầu tiên, ba bước, bước đi qua nguyên liệu, chỗ đổi sang đường dưới, và đoạn cuối. Tính cho $R = 1{,}65$.
:::

Đây là cả mười hai góc của tháp chúng ta. Máy tính đã tính chúng bằng hai quy tắc của trang này (@fig:dst-steps-frame-by-frame).

| Bậc | $y_n$ | $x_n$ | |
| ---: | ---: | ---: | --- |
| 1 | 0,950 | 0,884 | đỉnh |
| 2 | 0,909 | 0,799 | |
| 3 | 0,856 | 0,704 | |
| 4 | 0,797 | 0,611 | |
| 5 | 0,739 | 0,531 | |
| 6 | 0,689 | 0,470 | nguyên liệu |
| 7 | 0,628 | 0,403 | |
| 8 | 0,537 | 0,317 | |
| 9 | 0,417 | 0,223 | |
| 10 | 0,288 | 0,139 | |
| 11 | 0,173 | 0,077 | |
| 12 | 0,087 | 0,037 | nồi đun |

Góc thứ mười hai có 3,7 phần trăm. Con số này ở dưới mức 5 phần trăm mà ta đòi, nên bước cuối hơi dài. Nếu muốn so các thiết kế với nhau, hãy tính nó là một phần của bước: từ 0,077 bạn cần đến 0,050, còn bước thì đi đến 0,037. Đó là $0{,}027/0{,}040 = 0{,}67$ của một bước. Vậy cái tháp của chúng ta cần *11,7 bậc*. Không ai xây bảy phần mười của một bậc. Con số ấy chỉ nói bạn đang gần đến đâu.

Bậc cuối cùng là *nồi đun*. Chất lỏng chảy vào, hơi và chất lỏng đi ra, và chúng đồng ý với nhau. Vậy một cái tháp cho 11,7 bậc có 10,7 bậc ở trong thân tháp.

## Bàn tay bạn làm được {#sec:dst-hand}

::: figure fig:dst-draw-the-steps {fig=t2-09-draw-the-steps width=1 interactive=dst-draw-the-steps}
Bản vẽ trọn vẹn cho tháp của chúng ta. Trong bản chuyển động, bạn thay đổi tỉ số hồi lưu, hai độ tinh khiết và $\alpha$, và máy đếm các bước cho bạn. Dòng ở dưới cho biết nhiệt cho mỗi mol nguyên liệu.
:::

Hãy lấy giấy kẻ ô và vẽ hình vuông cạnh 20 cm, để một milimét là nửa phần trăm. Dùng bút chì nhọn. Như thế bạn phải tìm ra 12 góc, và góc số 3 của bạn phải nằm đâu đó giữa 0,70 và 0,71. Gần hai đầu, các bước nhỏ đến mức nét chì rộng bằng cả bước. Khi ấy hãy vẽ lại cái góc ấy theo tỉ lệ lớn hơn.

*Bàn tay có thể sai ở đâu?* Bạn bước đến nhầm đường khi đã ở dưới nguyên liệu. Bạn đếm cả các góc trên đường thẳng. Hoặc bạn dừng khi *hơi* có 5 phần trăm chứ không phải chất lỏng. Lần nào cũng hãy đặt ngón tay lên góc và gọi tên nó.

## Nguyên liệu vào nhầm tầng {#sec:dst-wrong-feed}

Giả sử ống nguyên liệu đi vào bậc 10 chứ không phải bậc 6. Chuyện gì xảy ra? Bạn phải ở lại trên đường trên cho đến bậc 10. Nhưng ở bên trái chỗ gặp nhau, đường trên càng lúc càng gần đường cong. Các bước co lại, và nhiều tầng hầu như chẳng làm gì (@fig:dst-feed-too-high-too-low).

::: figure fig:dst-feed-too-high-too-low {fig=t2-09-feed-too-high-too-low width=1}
Cùng hai sản phẩm ấy, với nguyên liệu vào ở ba chỗ. Vào ở bậc 6 thì tháp cần 11,7 bậc. Vào ở bậc 5 thì cần 12,2, và vào ở bậc 10 thì cần 14,3. Tính cho $R = 1{,}65$.
:::

Lệch chỗ tốt nhất một tầng thì chẳng tốn mấy: 12,2 hoặc 12,0 bậc thay vì 11,7. Lệch bốn tầng thì tốn gần ba bậc. Và nếu nguyên liệu vào ở bậc 4 hoặc cao hơn, hồi lưu này không còn đủ nữa: ở đó đường dưới nằm phía trên đường cong, và thêm bao nhiêu tầng cũng vô ích.

Vì thế nhiều tháp có hai hoặc ba ống cho nguyên liệu, cái này ở trên cái kia. Khi nguyên liệu thay đổi, người ta mở ống khác.

## Hai kĩ sư và một cây thước {#sec:dst-history}

Trước đó người ta đếm số tầng bằng cách nào? Phải tính bằng số, hết tầng này đến tầng khác. Năm 1925, Warren McCabe và Ernest Thiele công bố bảy trang có nhan đề *Graphical Design of Fractionating Columns* [@mccabethiele1925]. Ý của họ chính là ý bạn vừa dùng. Nếu các dòng ở mọi tầng như nhau thì đường làm việc là đường thẳng. Mà đường thẳng thì chỉ cần thước, không cần tính.

::: figure fig:dst-history-mccabe-thiele {fig=t2-09-history-mccabe-thiele width=1}
Một bàn vẽ của những năm 1920 với thước, bút chì và giấy kẻ ô. Các bước trên tờ giấy được tính bằng số của chúng tôi, không phải chép lại từ bài báo năm 1925.
:::

Ngày nay, máy tính giải các phép cân bằng nhiệt và vật chất cho nhiều chất trên từng tầng. Dù vậy, người thiết kế tháp vẫn vẽ hình này trước. Chỉ một cái nhìn là thấy các tầng làm được nhiều ở đâu, và chẳng làm được gì ở đâu.

::: figure fig:dst-check-count {fig=t2-09-check-count width=1}
Cho các câu hỏi. Một bản vẽ đã xong, có chữ cái ở năm chỗ.
:::

::: check chk:stepping-down
1. Bản vẽ trong @fig:dst-check-count có bao nhiêu bậc? Nguyên liệu vào ở bậc nào?
2. Gọi tên các chỗ từ a đến e: một bậc, một khoảng giữa hai tầng, nguyên liệu, sản phẩm đỉnh, sản phẩm đáy.
3. Trong bảng, hai con số nào cho bạn chất lỏng và hơi đi qua nhau giữa bậc 3 và bậc 4? Hãy kiểm tra chúng bằng đường trên.
4. Một cái tháp chạy với nguyên liệu vào ở bậc 8, mà chỗ tốt nhất là bậc 6. Những tầng nào làm quá ít việc, và nhìn hai nhiệt kế thì bạn thấy điều đó ra sao?
:::
