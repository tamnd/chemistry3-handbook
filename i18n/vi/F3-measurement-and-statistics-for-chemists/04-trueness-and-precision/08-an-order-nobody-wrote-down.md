---
title: Một thứ tự không ai ghi lại
source: content/F3-measurement-and-statistics-for-chemists/04-trueness-and-precision/08-an-order-nobody-wrote-down.md
source_hash: f654fe54
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một máy tính có chương trình bảng tính. Chưa có người nào làm thử trang này. Các con số ở phần "So sánh" do chúng tôi tính bằng một chương trình.

## Câu hỏi

Vòng thứ hai của thanh kim loại thấp hơn vòng thứ nhất. Bạn đã đọc điều đó trong chương này, và bây giờ bạn kiểm tra được trên 100 con số. Sau đó bài thực hành đi đến một chỗ mà chúng tôi không biết câu trả lời. Độ dời có như nhau ở mọi nơi không, trong mỗi khúc và ở mỗi điểm? Và nếu nó trông khác nhau, làm sao bạn tìm ra liệu nó *có* khác nhau thật không?

Hãy viết điều bạn chờ đợi trước khi mở bảng.

::: lab lab:tru-order (Một thứ tự không ai ghi lại) {kind=data data=youden-sp672}

**Lấy bảng.** Nó là `data/F3/youden-sp672/extract/rod.csv` trong các tệp của cuốn sách này, gõ lại từ [@youden1984, Table 6]. Mỗi dòng trong 50 dòng có số của khúc, số của điểm, kết quả thứ nhất và kết quả thứ hai. @fig:tru-lab-sign-table cho xem phần đầu của bảng.

::: figure fig:tru-lab-sign-table {fig=f3-04-lab-sign-table width=0.85}
Mười dòng của khúc 1, với hai cột mà bạn thêm vào. Mọi kết quả tính theo phần nghìn của một phần trăm. Số liệu: [@youden1984, Table 6].
:::

**Phần một, độ dời.**

1. **Hiệu.** Nhân mọi kết quả với 1000 để làm việc với các số nguyên nhỏ. Trong một cột mới, tính kết quả thứ nhất trừ kết quả thứ hai.
2. **Dấu.** Đếm các dòng có hiệu dương, có hiệu âm và có hiệu bằng không.
3. **Ngẫu nhiên.** Bỏ các số không ra. Trong phần lớn các chương trình bảng tính, `=2*BINOM.DIST(8;46;0.5;TRUE)` cho khả năng để một đồng xu lệch về một phía đến mức này hay hơn nữa. (Có chương trình cần dấu phẩy thay cho dấu chấm phẩy, và chương trình đặt theo tiếng Việt thì viết 0,5 thay cho 0.5.) Hãy điền các số đếm của chính bạn.
4. **Độ lớn.** Tìm trung bình của 50 hiệu, độ lệch chuẩn của chúng và độ không đảm bảo của trung bình. Trung bình cách số không bao nhiêu lần độ không đảm bảo?

**Phần hai, các khúc và các điểm.**

5. **Từng khúc một.** Tính hiệu trung bình cho mỗi khúc trong năm khúc. Ở một khúc nó bằng không. Khúc ấy có gì đặc biệt không? Trước hết hãy tính xem trung bình của mười hiệu phân tán bao nhiêu.
6. **Từng điểm một.** Bây giờ tính hiệu trung bình cho mọi điểm mang số 1, rồi cho mọi điểm mang số 2, đến số 10. Vẽ mười trung bình ấy theo số của điểm.
7. **Nói điều bạn thấy.** Viết một câu về hình của bạn. Rồi viết ra bạn sẽ thử điều ấy bằng cách nào. Hãy làm xong trước khi đọc tiếp.

**Phần ba, một phép thử.**

8. **Xáo.** Đặt một cột số ngẫu nhiên bên cạnh 50 hiệu rồi sắp xếp theo cột ấy. Bây giờ mỗi hiệu đứng ở một điểm không phải chỗ của nó. Vẽ lại hình của bước 6. Làm mười lần, rồi đặt mười hình ấy cạnh hình thật. Nếu có người trộn chúng lên, bạn có chọn ra được hình thật không?
9. **Đếm số lần nhìn.** Đến giờ bạn đã tìm bao nhiêu thứ khác nhau trong bảng này? Hãy ghi chúng ra, kể cả những thứ không cho thấy gì.

:::

## So sánh

Hãy tự làm trước đã.

- **Dấu.** 38 dương, 8 âm và 4 số không. Khả năng là $9{,}2\times10^{-6}$. Nếu chia đều các số không cho hai phía, như Youden đếm, thì được 40 chọi 10 và $2{,}4\times10^{-5}$.
- **Độ lớn.** Trung bình là 2,20, độ lệch chuẩn 3,65 và độ không đảm bảo 0,516. Trung bình cách số không 4,3 lần độ không đảm bảo. (@ex:tru-order có 4,2 vì ở đó dùng số 0,52 đã làm tròn.)
- **Từng khúc một.** Các trung bình là 3,1; 3,3; 0,0; 2,5 và 2,1 cho các khúc 1, 5, 20, 50 và 85. Trung bình của mười hiệu phân tán $3{,}65/\sqrt{10} = 1{,}2$, và năm trung bình này phân tán 1,3. Vậy khúc 20 không cần câu chuyện nào cả, dù nó trông lạ ở @fig:tru-lab-by-bar. Ngẫu nhiên là đủ.
- **Từng điểm một.** @fig:tru-lab-by-spot là hình của chúng tôi. Các trung bình là 5,2; 4,6; 3,2; 3,2; 1,8; 2,8; −0,8; 1,4; 1,2 và −0,6.

::: figure fig:tru-lab-by-bar {fig=f3-04-lab-by-bar width=0.85}
Hiệu giữa hai vòng ở năm khúc. Chấm nhỏ: mười hiệu của mỗi khúc. Chấm lớn: trung bình của chúng, và thanh đi qua mỗi chấm cho biết trung bình của mười hiệu phân tán đến đâu. Số liệu: [@youden1984, Table 6].
:::

::: figure fig:tru-lab-by-spot {fig=f3-04-lab-by-spot width=0.85}
Hiệu giữa hai vòng theo số của điểm. Mỗi chấm là trung bình của năm hiệu, mỗi khúc một hiệu, và thanh cho biết một trung bình như thế phân tán đến đâu. Đường đứt nét là trung bình của cả 50 hiệu. Số liệu: [@youden1984, Table 6].
:::

Bạn có viết "nó đi xuống" không? Chúng tôi cũng thế. Đây là cách nhìn của riêng chúng tôi vào các con số. Youden không nhắc đến nó, và chúng tôi không nói rằng nó có thật. Dưới đây là chỗ mà chúng tôi đã đi tới.

**Có thể là ngẫu nhiên không?** Chúng tôi cho một chương trình xáo 50 hiệu hai triệu lần. Mỗi lần nó đặt một đường thẳng qua mười trung bình. Một đường dốc bằng đường thật, lên hay xuống, xuất hiện 6 lần trong 10 000. @fig:tru-lab-shuffled có ba lần xáo đầu tiên. Lần thứ ba cũng đi xuống, 0,28 cho mỗi điểm, và ở đó chỉ là ngẫu nhiên chứ không có gì khác. Các chấm thật đi xuống 0,58.

::: figure fig:tru-lab-shuffled {fig=f3-04-lab-shuffled width=1}
Vẫn 50 hiệu ấy, mô phỏng theo một cách khác: mỗi hiệu được ngẫu nhiên giao cho một điểm. Đây là ba lần xáo đầu tiên của chương trình, và chúng tôi không chọn lựa chúng.
:::

**Nhưng chúng tôi đã nhìn nhiều hơn một lần.** Chúng tôi không hề định trước là sẽ nhìn độ dốc. Chúng tôi đã nhìn bảy thứ. Với các khúc, đó là độ phân tán của chúng và độ dốc từ khúc này sang khúc khác. Với các điểm, đó là độ phân tán của chúng, độ dốc từ điểm này sang điểm khác, và số chẵn so với số lẻ. Với cả bảng, đó là một độ dốc dọc theo các dòng và một độ dốc theo chiều ngang. Nếu một thứ khác nổi lên, chúng tôi đã kể cho bạn về thứ ấy. Bảy lần nhìn, mỗi lần 6 khả năng trong 10 000, cho nhiều nhất $7 \times 6 = 42$ trong 10 000, tức là 4 trong 1000. Đó là giá trị trên đơn giản. Nó hơi cao quá, vì vài lần nhìn trong bảy lần thấy gần như cùng một thứ. Trong chính hai triệu lần xáo ấy, ít nhất một trong bảy lần nhìn cho thấy một điều hiếm đến mức này 3 lần trong 1000.

Vậy ngẫu nhiên không phải là lời giải thích tốt, mà cũng chưa bị loại hẳn. Hơn nữa, bảy chỉ là số lần nhìn mà chúng tôi đã *tính*. Trước đó mắt chúng tôi đã lướt qua cả bảng rồi.

**Còn có thể là gì khác?** Kim loại biến mất khỏi mỗi hiệu, nên nguyên nhân không phải là một chỗ khác nhau trong kim loại. Có thể khi vòng thứ nhất bắt đầu thì máy hiện cao quá, rồi hạ xuống dần trong lúc các điểm lần lượt được làm. Muốn thế thì mọi điểm số 1 phải được làm sớm và mọi điểm số 10 phải được làm muộn. Bảng không cho biết thứ tự bên trong một vòng. Có thể nó liên quan đến vị trí, vì các điểm được đánh số từ mép trên của mặt cắt xuống mép dưới [@youden1984, Figure 3]. Chúng tôi không biết. Nếu thứ tự đã được ghi lại, thêm một cột nữa là trả lời xong.

**Làm sao tìm ra được?** Không phải với bảng này. Nó đã làm ta tò mò, nên nó không thể kiêm luôn vai người phân xử. Phải có người lấy các điểm mới, ghi giờ của mỗi lần phân tích, và xáo các điểm trước khi làm. Và họ phải nói trước là sẽ nhìn vào hình nào, chỉ một hình thôi. Bạn chờ đợi thấy gì trong hình ấy nếu nguyên nhân là thời gian, và thấy gì nếu nguyên nhân là vị trí?

## Thay đổi một điều

- Hãy nhìn riêng vòng thứ nhất. Các kết quả ở điểm 1 có cao hơn các kết quả ở điểm 10 không? Còn trong vòng thứ hai? Điều đó gợi ý gì, và vì sao bây giờ bạn phải đếm chín lần nhìn chứ không phải bảy?
- Bỏ cặp có con số 0,082 lẻ loi ra. Trung bình thay đổi thế nào, và số đếm các dấu thay đổi thế nào? Cái nào trong hai cái cảm thấy một kết quả lạ rõ hơn?
- Dùng bảng tính đặt ra 50 hiệu, tất cả từ cùng một đường cong hình chuông. Hãy tìm trong đó cho đến khi thấy một quy luật. Mất bao lâu?
