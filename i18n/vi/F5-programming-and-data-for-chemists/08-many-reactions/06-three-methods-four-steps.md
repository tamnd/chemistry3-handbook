---
title: Ba phương pháp, bốn bước
source: content/F5-programming-and-data-for-chemists/08-many-reactions/06-three-methods-four-steps.md
source_hash: af483395
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã đọc rằng một bước có thể quá dài, và bước nhìn từ điểm cuối thì luôn êm. Đừng tin chỉ vì sách in như thế. Mười hai lượt chạy ngắn sẽ cho bạn thấy.

## Một bảng có mười hai ô {#sec:mny-lab}

**Chưa có người nào làm thử.** Một chương trình đã làm cả mười hai lượt chạy, và một chương trình thứ hai bằng ngôn ngữ khác đã làm lại chúng. Chưa có người nào làm bài này giúp chúng tôi, cả với máy tính lẫn trên giấy.

**Câu hỏi.** Trong ba phương pháp, bạn tin được phương pháp nào với bước 0,001 s, và phương pháp nào với bước 0,0005 s?

Phương pháp thứ ba, `middle`, là của Heun: một bước lấy độ dốc ở điểm đầu, đi đến điểm cuối, lấy độ dốc ở đó, rồi đi lại từ đầu với trung bình của hai độ dốc (@sec:num-heun). Nó chính xác hơn Euler. Nó có ổn định hơn không? Hãy viết điều bạn đoán ra trước khi bắt đầu: ______.

::: figure fig:mny-lab-table {fig=f5-08-lab-robertson-table width=1}
Bảng để điền. Đáp án đúng ở 40 s là A = 0,7158271.
:::

:::: lab lab:mny-robertson (Mười hai lượt chạy của một phản ứng yên lặng) {kind=data data=none}

1. Chép bảng của @fig:mny-lab-table ra một tờ giấy.

**Với máy tính.**

2. Vào thư mục `examples` và bắt đầu với ô đã điền sẵn: `go run ./F5/cmd/08-steps middle 0.001 40`. Hãy so.
3. Làm mười một lượt chạy còn lại. Đặt `beginning`, `middle` hay `end` vào lệnh, cùng một trong bốn độ dài của bước. Ghi vào mỗi ô giá trị của A ở 40 s, hoặc thời điểm mà lượt chạy vỡ.
4. Xem lại những lượt chạy đã vỡ. Ghi bên cạnh mỗi lượt: lần đầu tiên có một lượng nhỏ hơn 0 là lúc nào.

**Hoặc trên giấy, với bút chì.**

2. Lấy một sự phân huỷ thay cho cả mạng, và chỉ một bước từ lượng bằng 1. Lượng mới là $1 - z$ với độ dốc ở điểm đầu, $1 - z + z^2/2$ với độ dốc trung bình, và $1/(1 + z)$ với độ dốc ở điểm cuối. Ở đây $z$ là $kh$.
3. Điền mười hai ô cho $z = 0{,}5$; 1; 1,5 và 3.
4. Tìm những ô mà ở đó còn lại nhiều hơn lúc đầu, hoặc ít hơn 0.

::::

**Bạn nên tìm thấy gì.** Với máy tính:

| | 0,01 s | 0,001 s | 0,0005 s | 0,00025 s |
| :-- | --: | --: | --: | --: |
| beginning | vỡ ở 0,04 s | vỡ ở 9,388 s | 0,7158253 | 0,7158262 |
| middle | vỡ ở 0,02 s | vỡ ở 10,15 s | 0,7158271 | 0,7158271 |
| end | 0,7158620 | 0,7158306 | 0,7158288 | 0,7158279 |

Trên giấy:

| $z$ | 0,5 | 1 | 1,5 | 3 |
| :-- | --: | --: | --: | --: |
| với độ dốc ở điểm đầu | 0,500 | 0,000 | −0,500 | −2,000 |
| với độ dốc trung bình | 0,625 | 0,500 | 0,625 | 2,500 |
| với độ dốc ở điểm cuối | 0,667 | 0,500 | 0,400 | 0,250 |
| đúng | 0,607 | 0,368 | 0,223 | 0,050 |

Trước hết hãy đọc theo hàng. Chừng nào còn đứng vững, `middle` là phương pháp chính xác nhất, hơn hẳn hai phương pháp kia. Với 0,0005 s, cả bảy chữ số đều đúng. Nhưng nó vỡ ở gần đúng độ dài làm Euler vỡ. Trong bảng làm trên giấy bạn thấy lí do: với $z = 3$, từ 1 nó để lại 2,5. Chính xác và ổn định là hai đức tính khác nhau.

Rồi hãy đọc hàng cuối từ phải sang trái. Bước dài gấp bốn mươi lần, và cứ mỗi lần dài thêm thì đáp án kém đi một chút, không gây tiếng động nào.

Bây giờ đến các cột. Với 0,001 s, hai phương pháp vỡ và một phương pháp đến nơi. Với 0,0005 s thì cả ba đều đến nơi, và lúc đó `end` là kém nhất. Vậy đáp án cho câu hỏi không phải là một cái tên. Nó tuỳ ở bước, và bước tuỳ ở phần nhanh nhất.

**Không thành công?** Nếu lượt chạy của bạn vỡ ở 9,3 hay 9,4 s thì không có gì sai: những chữ số cuối của một cơn bão là tuỳ ở máy. Nếu chương trình nói không tìm thấy tệp chứa ba giai đoạn, bạn đang ở nhầm thư mục. Nếu `end` in ra một giá trị của A nhỏ hơn 0,7158, bạn đã đọc nhầm hàng.

**Đổi một thứ.** Chạy `end` với bước 4 s. Như thế là mười bước, và A thành 0,7282. Rồi thử một bước duy nhất dài 40 s. Chương trình từ chối, vì các số đoán của nó không chịu đứng yên. Bạn cho nó số đoán đầu tiên nào thì tốt hơn?

::: figure fig:mny-dominoes {fig=f5-08-lab-dominoes-fast-slow width=1}
Một bức tranh để kể cho bạn mình. Nếu bạn quay phim hàng quân này, phần nhanh cần nhiều hình, rồi suốt một lúc lâu hình nào trông cũng như nhau.
:::

## Vậy cứ lấy bước nhỏ nhất? {#sec:mny-smallest}

Sau cái bảng này, có thể bạn muốn được yên tâm mãi mãi, và chọn một bước ngắn hơn mức cần thiết cả nghìn lần.

::: misconception mis:mny-smaller (Bước nhỏ hơn bao giờ cũng tốt hơn)
Trong hàng `beginning`, ô cuối tốt hơn ô trước nó. Vậy bước tốt nhất phải là bước nhỏ nhất mà máy tính chịu được. Trong @sec:mny-lab, điều đó đúng với mọi hàng. Nhưng nó không đúng mãi.

::: figure fig:mny-smaller {fig=f5-08-error-smaller-is-always-better width=1}
Một sự phân huỷ, A → B với 0,04 mỗi giây, từ đầu đến 40 s. Cùng một chương trình đã chạy với các số 7 chữ số và với các số 16 chữ số.
:::

Mỗi bước đều làm tròn (@def:tst-rounding-error). Với 7 chữ số, sai số giảm cho đến khoảng một trăm nghìn bước, rồi lại tăng (@fig:mny-smaller). Với một trăm triệu bước, chương trình nói rằng toàn bộ A vẫn còn đó. Một bước khi ấy lấy đi chưa đến nửa đơn vị của chữ số cuối, và lần nào máy cũng làm tròn trở lại thành 1. Với 16 chữ số thì trong ví dụ này bạn không gặp bức tường ấy. Trước đó bạn đã gặp một bức tường khác: sự kiên nhẫn của mình.

Chúng tôi chưa đọc nghiên cứu nào về ý này.
:::

Vậy bước tốt nhất là bước dài nhất mà vẫn đủ tốt. Giờ bạn đã có một chương trình đi tìm nó.
